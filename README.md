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

## Novidades da v3
- **Retomada automática depois do bloqueio**: quando a câmera trava ao bloquear a tela, o app agora retoma sozinho ao desbloquear — reabre a câmera e volta a transmitir com o **mesmo código**, sem precisar digitar de novo. No visualizador, se o vídeo parar, aparece "Câmera pausou — aguardando…" e ele tenta reconectar sozinho ao mesmo código a cada 5 segundos (até 2 minutos). O aviso ao bloquear ficou mais claro: use 🌙 Tela escura em vez do botão de ligar/desligar.
- **Limite honesto (continua valendo)**: com a tela totalmente apagada e o celular bloqueado, o Android suspende o WebView e a câmera para — nenhum app por WebView filma assim. A retomada automática serve para um bloqueio breve; para filmar a noite toda, o jeito certo continua sendo o modo 🌙 Tela escura.
- **Girar e espelhar**: botões **↻ Girar 90°** (0° → 90° → 180° → 270°) e **⇄ Espelhar** na câmera e no visualizador. A rotação vale também para a foto e para o replay, é salva no aparelho e é sincronizada entre câmera e visualizador (mudar de um lado muda do outro, com aviso "Rotação alterada para 180°"). Na primeira abertura, o app usa o ângulo da tela para sugerir a rotação, mas nunca muda uma escolha que você já salvou.
- **Imagem sem esticar**: o vídeo agora usa `object-fit: contain` com a proporção real do stream (a resolução real aparece na tela, ex.: 1920x1080 ou 1280x720 quando cai para 720p). No visualizador há o botão **Ajustar (sem esticar)** (padrão, com barras pretas) e **Preencher** (corta as bordas). O zoom continua funcionando junto com a rotação.

## Novidades da v2
- **Tela escura (modo 🌙 Tela escura)**: o Android desliga a câmera quando a tela apaga de verdade — nenhum app de câmera por WebView consegue filmar com a tela totalmente apagada e o celular bloqueado. O que a v2 faz: (1) Wake Lock do navegador reforçado — pede de novo se for liberado, a cada 10 s, ao voltar para o app e ao ganhar foco; (2) plugin nativo `@capacitor-community/keep-awake` (FLAG_KEEP_SCREEN_ON) como segunda camada; (3) vídeo mudo em loop (truque NoSleep) como terceira camada; (4) o botão **🌙 Tela escura** deixa a tela toda preta (toque para acender) e o app continua filmando — é o jeito certo de deixar a câmera ligada a noite toda sem gastar a tela. Se a tela apagar mesmo assim, aparece o aviso: "A tela apagou — a transmissão pode parar. Use o modo Tela escura." A tela também mostra "Tela acesa: sim (navegador/app)".
- **Voltar no vídeo e voltar ao vivo (Visualizador)**: ao conectar, o app grava sozinho o vídeo recebido em clipes de ~30 segundos e guarda os últimos 30 minutos (só na memória do aparelho, nada vai para servidor). Abaixo do vídeo há uma **linha do tempo** com pontos vermelhos nos movimentos detectados, botões **-10s** e **-30s** e o botão **● AO VIVO**. Arrastar a linha do tempo ou tocar -10s/-30s entra no modo **REPLAY** (mostra "⏪ REPLAY — HH:MM:SS"); tocar em **● AO VIVO / Voltar ao vivo** volta para o vídeo ao vivo na hora. A gravação manual (botão Gravar) e a foto continuam funcionando como antes.
- **Limite honesto**: com a tela apagada e o celular bloqueado, o Android suspende o WebView e a transmissão para — só um app nativo com serviço em primeiro plano (foreground service + Camera2) resolveria isso, o que é um outro projeto. A Tela escura é a solução dentro deste app.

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
