<!--
SPDX-FileCopyrightText: 2026 José M. Requena Plens
SPDX-License-Identifier: MIT
-->

# Kleidos: el nombre y cómo llegó hasta aquí

## De dónde viene el nombre

Kleidos es una palabra griega escrita con letras latinas. En griego antiguo, κλείς (kleís) es la llave, y κλειδός (kleidós), su genitivo: «de la llave». El proyecto pronuncia su nombre «kléi-dos» (/ˈklei̯.dos/), en dos sílabas y con el acento en la primera: es su pronunciación propia, distinta de la del genitivo griego, que lo lleva en la última. La palabra no siempre nombró la llave tal como la conocemos. El diccionario griego-inglés de Liddell, Scott y Jones le da como primera acepción la barra o el cerrojo que mantenía cerrada una puerta, y solo después la llave; la misma palabra nombraba también la clavícula, probablemente, dice el diccionario, por su forma de gancho. El griego la ha conservado: en griego moderno, la llave es κλειδί (kleidí), que viene de κλείς a través de un diminutivo, y es también la clave de un cifrado.

La palabra tiene parientes en muchas lenguas. El latín *clavis*, también «llave», viene de la misma raíz indoeuropea que κλείς. De *clavis* vienen el español *llave*, el francés *clef* y el italiano *chiave*, y de su diminutivo *clavicula*, «llave pequeña», el español *clavícula* y el inglés *clavicle*.

## Por qué una palabra griega

El proyecto no nació como Kleidos. Al principio estaba pensado solo para las placas M5Stick de M5Stack, esas pequeñas Stick con una pantalla y unos pocos botones, y el nombre que iba a llevar lo decía tal cual: StickPass.

Luego llegó a otras placas, y el nombre dejó de encajar. Un ordenador de bolsillo con teclado, una placa con pantalla táctil y otra con papel electrónico no son Stick, y un nombre atado a una forma de aparato habría seguido diciendo que el proyecto era solo para esa forma. José M. Requena Plens, que hace Kleidos, buscó un nombre que cualquiera pudiera pronunciar, hable la lengua que hable, y que dijera de alguna manera qué es. Se decidió por una palabra derivada del griego.

Una llave encaja con lo que hace el proyecto. Mantiene cerrada una puerta y se la abre a quien la tiene. Kleidos hace lo mismo con tus contraseñas: las guarda cifradas en la placa y escribe una solo para quien ha desbloqueado la placa en la propia placa. El símbolo también lo dice: una cerradura dentro de un anillo.

## De las Stick a diez placas

Las M5Stick fueron las primeras. Hoy Kleidos funciona en diez placas de M5Stack y LILYGO, con dos familias de chip:

- Con el ESP32-S3: M5StickS3, M5Stack Cardputer ADV, M5Stack Cardputer v1.1, LILYGO T-Deck Plus, M5Stack CoreS3 SE.
- Con el ESP32 clásico: M5StickC Plus2, M5StickC Plus 1.1, M5StickC Plus SE, M5Stack CoreInk, M5Stack Core2 v1.3.

Se diferencian en casi todo lo que se toca: botones en una Stick, un teclado, una pantalla táctil, una rueda y papel electrónico. Cuatro siguen siendo Stick. El nombre cubre ahora las seis que no lo son.

## Desde 2022

José lleva intentando hacer un gestor de contraseñas por hardware desde 2022, y durante años el proyecto siguió el camino de tantos proyectos personales: empezado, aparcado, retomado y vuelto a aparcar.

En abril de 2026 empezó el desarrollo de verdad, y esta vez no se detuvo. Las primeras versiones que funcionan llegaron en junio y julio de 2026. Desde entonces, los meses se han dedicado a convertir una versión que funciona en una de la que te puedes fiar.

## Por qué todavía no está publicado

A 17 de noviembre de 2026, Kleidos sigue en desarrollo y no hay nada que descargar. Es a propósito: el firmware tiene que ser sólido antes de ofrecérselo a la comunidad. Un gestor de contraseñas guarda lo que no te puedes permitir perder ni dejar que se filtre, y uno que pierde una entrada, deja fuera a su dueño o cede ante un atacante hace más daño que no tener ninguno. Así que Kleidos espera hasta que se le puedan confiar tus contraseñas.

Todavía no lo ha auditado nadie independiente. Lo que falta antes de publicarlo, y en qué orden, está en la hoja de ruta: <https://kleidos.dev/es/roadmap/>. De qué protege y de qué no, amenaza por amenaza: <https://kleidos.dev/es/security/>.
