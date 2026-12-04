"""Adiciona as permissoes de camera/mic ao AndroidManifest gerado pelo Capacitor.

Uso: python3 scripts/patch_manifest.py (rodado no workflow apos `npx cap sync android`).
Insere CAMERA, RECORD_AUDIO, MODIFY_AUDIO_SETTINGS e WAKE_LOCK antes de
<application>, se ainda nao existirem. O plugin @capacitor/camera ja declara
CAMERA via manifest merger, mas RECORD_AUDIO e WAKE_LOCK precisam ser
adicionados aqui para o getUserMedia e o wake lock funcionarem no WebView.
"""
import os
import sys

PATH = 'android/app/src/main/AndroidManifest.xml'
PERMS = [
    'android.permission.CAMERA',
    'android.permission.RECORD_AUDIO',
    'android.permission.MODIFY_AUDIO_SETTINGS',
    'android.permission.WAKE_LOCK',
]


def main():
    if not os.path.exists(PATH):
        print('AndroidManifest nao encontrado: ' + PATH)
        sys.exit(1)
    xml = open(PATH, encoding='utf-8').read()
    added = []
    for perm in PERMS:
        tag = '<uses-permission android:name="%s" />' % perm
        if perm not in xml:
            xml = xml.replace('<application', tag + '\n    <application', 1)
            added.append(perm)
    open(PATH, 'w', encoding='utf-8').write(xml)
    print('Permissoes adicionadas: ' + (', '.join(added) if added else 'nenhuma (ja existiam)'))


if __name__ == '__main__':
    main()
