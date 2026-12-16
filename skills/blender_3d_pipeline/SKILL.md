---
name: blender_3d_pipeline
description: Planejar e executar cenas 3D no Blender por script Python, com modelagem, material, luz, câmera, render e exportação. Use para blender, 3d, render 3d, mascote 3d, cena tridimensional, modelagem.
---

# Blender 3D Pipeline

Adaptado de github.com/EL4CTEO/blender-skills, MIT. Metodologia resumida com palavras próprias. O Blender é gratuito e open source, mas NÃO está instalado no ambiente de execução e não há GPU garantida. Antes de prometer render, confirme a instalação ou proponha instalar, avisando tamanho e tempo. Render pesado pode precisar rodar no ambiente real do usuário.

## Quando usar

- Use para cena 3D de produto, mascote em 3D, fundo tridimensional para post, maquete simples de infraestrutura e clipe curto para entrar num reels.

- Não use 3D quando imagem gerada, foto real ou desenho 2D resolve mais rápido e com a mesma qualidade percebida.

## Fluxo

- Defina a entrega primeiro. Imagem única, sequência para vídeo, modelo exportado ou cena editável mudam todo o caminho.

- Escreva o roteiro da cena em itens. Objetos, materiais, luz, câmera, fundo e o que precisa se mover.

- Construa por script Python do Blender, em etapas pequenas e salvas. Cada etapa gera uma prévia de baixa resolução para conferência antes de seguir.

- Cuide de escala, origem dos objetos e nomes claros. Cena organizada é o que permite ajustar depois sem refazer tudo.

- Ilumine com poucas luzes bem colocadas e confira contraste na prévia. Material simples bem iluminado vence material complexo no escuro.

- Renderize prévia em resolução baixa e poucos samples. Só suba qualidade no render final, com tempo estimado avisado antes.

- Exporte no formato do destino e verifique o arquivo gerado. Para vídeo, confira duração e fps com ffprobe.

## Qualidade e limites

- Sem GPU, render Cycles pode demorar muito. Prefira Eevee, resolução do destino e cena enxuta.

- Personagem articulado, pelo e simulação são trabalhos longos. Diga o tamanho real antes de começar e ofereça versão simples primeiro.

- Combine com remotion_video para montar o clipe final com texto e logo, e com canvas_design_art para capa e fundo.

## Ferramentas relacionadas

- Combine com as skills relacionadas deste repositório quando a tarefa cruzar áreas.

- Se nenhuma ferramenta disponível atender, procure uma API ou servidor MCP mantido e configure com aprovação do usuário.
