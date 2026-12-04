# Câmera Wi-Fi HD 📹

Transforme um celular parado em câmera de segurança **HD e grátis**, na mesma Wi-Fi — sem assinatura e sem pagar por qualidade de imagem.

## Como funciona
1. Instale o APK nos dois celulares.
2. No celular parado, abra o app e toque em **📷 Câmera**. Ele mostra um código (e um QR code).
3. No seu celular, toque em **👀 Visualizador**, digite o código e toque em **Conectar**.
4. Pronto: vídeo ao vivo em HD (até 1080p, conforme a câmera do aparelho).

Os dois aparelhos precisam estar na **mesma Wi-Fi**. A sinalização usa a internet só para os aparelhos se encontrarem; o vídeo vai direto de um celular para o outro pela rede local — por isso o HD é grátis.

## Funcionalidades
- **Câmera**: transmissão em HD (1080p), trocar câmera frontal/traseira, lanterna, manter a tela acesa, detecção de movimento com alerta e foto automática, foto e gravação local.
- **Visualizador**: vídeo ao vivo em HD, tela cheia, foto, gravação, zoom, brilho, mudo, registro de alertas de movimento com horário e indicador de qualidade/latência da conexão.
- Sem conta, sem login, sem pagamento.

## APK
O APK é gerado automaticamente pelo GitHub Actions a cada push na branch `main` (workflow `.github/workflows/build-apk.yml`). Baixe em **Actions → Build APK → Artifacts → camera-wifi-hd-apk** (`app-debug.apk`).

Para rodar localmente:
```bash
npm install
npx cap add android
npx cap sync android
cd android && ./gradlew assembleDebug
```

## Permissões
O app pede Câmera e Microfone no celular que vira câmera. Deixe o celular-câmera sempre no carregador e na Wi-Fi.
