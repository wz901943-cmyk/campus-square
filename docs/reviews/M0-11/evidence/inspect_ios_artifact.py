#!/usr/bin/env python3
"""Read-only ZIP/plist/Mach-O inspection. Does not extract, install, or execute an app."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import plistlib
import struct
import zipfile


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def macho(raw):
    magic = raw[:4]
    fat = {
        bytes.fromhex('cafebabe'): ('>', False),
        bytes.fromhex('bebafeca'): ('<', False),
        bytes.fromhex('cafebabf'): ('>', True),
        bytes.fromhex('bfbafeca'): ('<', True),
    }
    if magic in fat:
        endian, is64 = fat[magic]
        count = struct.unpack_from(endian+'I', raw, 4)[0]
        if not 0 < count < 100:
            raise ValueError('Invalid fat architecture count')
        result = []
        for index in range(count):
            entry = 8+index*(32 if is64 else 20)
            offset, size = struct.unpack_from(endian+('QQ' if is64 else 'II'), raw, entry+8)
            if size < 28 or offset+size > len(raw):
                raise ValueError('Invalid architecture bounds')
            child = raw[offset:offset+size]
            if child[:4] in fat:
                raise ValueError('Nested fat binaries are not accepted')
            result.extend(macho(child))
        return result
    thin = {
        bytes.fromhex('cffaedfe'): ('<', True),
        bytes.fromhex('cefaedfe'): ('<', False),
        bytes.fromhex('feedfacf'): ('>', True),
        bytes.fromhex('feedface'): ('>', False),
    }
    if magic not in thin:
        return []
    endian, is64 = thin[magic]
    cpu, subtype, kind, count, commands_size, flags = struct.unpack_from(endian+'6I', raw, 4)
    pos = 32 if is64 else 28
    end = pos+commands_size
    if end > len(raw) or count > commands_size//8:
        raise ValueError('Invalid Mach-O command bounds')
    result = {'cpu': {0x100000c:'arm64', 0x1000007:'x86_64', 12:'arm', 7:'i386'}.get(cpu, hex(cpu)),
              'build_versions': [], 'code_signature_load_command_present': False}
    for _ in range(count):
        cmd, size = struct.unpack_from(endian+'II', raw, pos)
        if size < 8 or pos+size > end:
            raise ValueError('Invalid load command')
        if cmd == 0x32:
            if size < 24:
                raise ValueError('Truncated build version')
            platform, minos, sdk, tools = struct.unpack_from(endian+'4I', raw, pos+8)
            version = lambda v: f'{v>>16}.{(v>>8)&255}.{v&255}'
            result['build_versions'].append({
                'platform_code': platform,
                'platform': {1:'macOS', 2:'iOS', 7:'iOSSimulator'}.get(platform, str(platform)),
                'minimum_os': version(minos), 'sdk': version(sdk)})
        if cmd == 0x1d:
            result['code_signature_load_command_present'] = True
        pos += size
    return [result]


def inspect(archive, expected_sha):
    raw = archive.read_bytes()
    digest = sha256(raw)
    if digest != expected_sha:
        raise ValueError('Archive SHA-256 differs from expected reviewed artifact')
    files, plists, binaries = [], [], []
    keys = ['CFBundleIdentifier','CFBundleExecutable','CFBundleShortVersionString','CFBundleVersion',
            'CFBundleSupportedPlatforms','DTPlatformName','DTPlatformVersion','DTSDKName','DTSDKBuild',
            'DTXcode','DTXcodeBuild','BuildMachineOSBuild','MinimumOSVersion','UIDeviceFamily']
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        if len(entries) > 100000 or sum(x.file_size for x in entries) > 2*1024**3:
            raise ValueError('Archive exceeds inspection limits')
        names = [x.filename for x in entries]
        if len(names) != len(set(names)):
            raise ValueError('Duplicate archive entries')
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or '\\' in name or ':' in name:
                raise ValueError('Unsafe archive member path')
        bad = z.testzip()
        if bad:
            raise ValueError('CRC failure: '+bad)
        for entry in entries:
            if entry.is_dir():
                continue
            body = z.read(entry.filename)
            files.append({'path':entry.filename, 'bytes':len(body), 'sha256':sha256(body)})
            if entry.filename.endswith('/Info.plist'):
                info = plistlib.loads(body)
                plists.append({'path':entry.filename, 'values':{k:info[k] for k in keys if k in info}})
            arches = macho(body)
            if arches:
                binaries.append({'path':entry.filename, 'sha256':sha256(body), 'architectures':arches})
    runner = next(x for x in plists if x['path']=='Runner.app/Info.plist')['values']
    if runner['DTPlatformName'] != 'iphonesimulator':
        raise ValueError('App plist is not an iOS simulator target')
    if not binaries or not any(x['path']=='Runner.app/Runner' for x in binaries):
        raise ValueError('Missing Runner executable')
    for binary in binaries:
        if not binary['architectures']:
            raise ValueError('Missing architectures')
        for arch in binary['architectures']:
            if not arch['build_versions'] or any(x['platform_code'] != 7 for x in arch['build_versions']):
                raise ValueError('Non-simulator or unidentified platform in '+binary['path'])
    if sha256(archive.read_bytes()) != digest:
        raise ValueError('Source artifact changed during inspection')
    return {'archive_sha256':digest, 'archive_bytes':len(raw), 'zip_crc_all_entries':'passed',
            'files':files, 'plists':plists, 'macho_binaries':binaries,
            'runner_simulator_platform_verified':True, 'archive_contents_extracted_or_executed':False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', required=True, type=Path)
    parser.add_argument('--expected-sha', required=True)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    if args.output.resolve() == args.archive.resolve():
        raise ValueError('Output must not overwrite the archive')
    result = inspect(args.archive, args.expected_sha)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    print(json.dumps({'zip_crc':'passed', 'sha256':result['archive_sha256'], 'files':len(result['files']),
                      'simulator_binaries':len(result['macho_binaries'])}))


if __name__ == '__main__':
    main()
