# Optimización de Minecraft (Java Edition)

PC objetivo: i3 4ta Gen, 8GB RAM, Intel HD Graphics

## Pasos rápidos (5 minutos)
- Resolución: 1280x720
- V-Sync: Off
- Gráficos: Fast
- Smooth Lighting: Off
- Render Distance: 6-8 chunks (vanilla) / 4-6 con mods
- Partículas: Minimal
- Clouds: Off
- Entity Shadows: Off
- Mipmap Levels: 0
- Biome Blend: 1x1

## Launcher (JVM Args)
- Abre: Launcher > Instalaciones > tu perfil > Editar > Más opciones.
- Copia las opciones de `minecraft_jvm_args.txt`.
- Memoria sugerida: `-Xms2G -Xmx4G`.

## Mods de rendimiento (elige uno)
- Fabric + Sodium + Lithium + Starlight (recomendado)
- OptiFine (más sencillo, menos eficiente que Sodium)

### Fabric (rápido)
1. Instala Fabric Loader (https://fabricmc.net)
2. Coloca en mods:
   - Sodium (render)
   - Lithium (servidor/física)
   - Starlight (luz)
   - FerriteCore (RAM)
   - EntityCulling (culling)

### OptiFine (simple)
1. Descarga la versión compatible con tu Minecraft.
2. Doble clic para instalar, selecciona en el Launcher.
3. En video settings:
   - Graphics: Fast
   - Smooth Lighting: Off
   - Dynamic Lights: Off
   - Fast Render: On (si no rompe shaders)
   - Performance: Activar todas las opciones "Fast/On"

## Video Settings detallado
- Graphics: Fast
- Smooth Lighting: Off
- VSync: Off
- Max Framerate: Unlimited
- Biome Blend: 1x1
- Clouds: Off
- Fullscreen: On (mejor rendimiento)
- Particles: Minimal
- Mipmap: 0
- Entity Shadows: Off
- Render Distance: 6-8 (vanilla), 4-6 (con mods)
- Simulation Distance: 6
- Use VBOs: On

## Intel HD Tips
- Panel Intel: Máximo rendimiento, VSync Off.
- BIOS: DVMT Pre-Allocated 512MB si es posible.

## Reducción de lag
- Cierra Chrome/Discord/Spotify.
- Usa Ethernet si juegas servidores.
- Cambia DNS a 8.8.8.8 / 1.1.1.1.

## Problemas comunes
- Stuttering: baja Render Distance; activa Sodium; reduce Biome Blend.
- Alto uso RAM: -Xmx4G máximo; instala FerriteCore.
- Caídas de FPS: VSync Off; resolución 1280x720; partículas Minimal.

## Objetivo de FPS
- Vanilla 1.20+ sin mods: 60+ FPS
- Con Sodium/Lithium: 80-120 FPS
- Con OptiFine: 60-90 FPS

## Verificación
- F3: muestra FPS y chunks.
- Ajusta hasta mantener >60 FPS en biomas densos.
