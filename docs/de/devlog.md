---
layout: page
title: Entwicklertagebuch
description: Ein Entwickler, eine KI als Kollege und Skripte statt Handarbeit.
---

<section class="band steel"><div class="in">

# Wie das Spiel entsteht

<p class="lead">Ein Entwickler, eine KI als Kollege und Skripte statt Handarbeit. Hier siehst du, was womit entstanden ist.</p>

</div></section>

<section class="band "><div class="in">

<article class="post"><div class="pic"><img src="/img/log_bow.jpg" alt="Code baut den Hafen"></div><div>

## Code baut den Hafen

Die Karte ist nicht von Hand zusammengesetzt. Ein Skript in Blender erzeugt den Bausatz aus Gebäuden, Containern und Kränen in Metern, ein zweites baut daraus in Unity die Szene. Soll eine Gasse breiter werden, ist das eine Zahl und ein neuer Bau.

Nach jedem Bau gehen Prüfungen durch die Szene: ob zu jedem Ort zwei Wege führen, ob die Treppen begehbar sind und ob nichts in der Luft hängt.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_ak.jpg" alt="Waffen nach Vorbildern"></div><div>

## Waffen nach Vorbildern

Die ersten Gewehre sahen aus wie Spielzeug. Der Griff stand falsch, der Verschluss war zu lang. Geholfen hat, Fotos echter Waffen zu vermessen und ein Teil nach dem anderen zu verbessern.

Heute hat jede Waffe mehr als hunderttausend Dreiecke, eigene Markierungen und gemeinsame Aufnahmen, sodass eine Optik von der einen auf die andere passt.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_hands.jpg" alt="Hände, die halten"></div><div>

## Hände, die halten

Die Bewegungen der Hände berechnet FPS Forge Kit, unser Add-on für Blender. Die Finger schließen sich um die echte Form der Waffe, und dieselben Clips funktionieren dann an Gewehr, Flinte und Pistole.

Die Haut sah anfangs aus wie Plastik. Weniger Glanz, Poren, Adern, Nägel und Schmutz haben geholfen.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_soldiers.jpg" alt="Soldaten aus einem Schrank"></div><div>

## Soldaten aus einem Schrank

Alle drei Seiten teilen ein Skelett und dieselben Bewegungen. Sie unterscheiden sich nur in dem, was sie tragen, und jedes Stück lässt sich austauschen. Jedes Teil wird zweimal modelliert: mit jeder Naht und noch einmal leicht für das Spiel. Die Details wandern dann in eine Textur.

Die Hose brauchte mehrere Anläufe. Erst saß sie wie Leggings, dann war der Schritt zu hoch. Jetzt fällt sie wie eine Arbeitshose.

</div></article>

</div></section>

<section class="band fog"><div class="in">

## Werkzeuge, die helfen

<div class="tools">

<div class="place">

### [FPS Forge Kit](https://skriptyrobert.github.io/fps-forge-kit-docs/)

Unser Add-on für Blender: Hände, Griffe, Teile und Waffenanimationen aus der Ich-Perspektive.

</div>

<div class="place">

### Tactical Rig Forge Kit

Unser Add-on für Figuren: Skelett, Gewichte, Ausrüstung in Slots und Detailstufen. Noch nicht öffentlich.

</div>

<div class="place">

### [Claude Code](https://claude.com/claude-code)

Die KI von Anthropic. Sie schreibt die Skripte, modelliert damit, prüft die Ergebnisse und macht Fehler, die wir dann gemeinsam beheben.

</div>

<div class="place">

### [Unity 6](https://unity.com)

Die Engine des Spiels mit dem URP-Renderer.

</div>

<div class="place">

### [MCP for Unity](https://github.com/CoplayDev/unity-mcp)

Verbindet Claude mit dem geöffneten Unity-Editor.

</div>

<div class="place">

### [Blender](https://www.blender.org)

Modelle, Stoffe, Backen der Texturen und Export.

</div>

<div class="place">

### [Human Base Meshes](https://www.blender.org/download/demo-files/)

Körper von Blender Studio (CC0), mit denen Figuren und Hände beginnen.

</div>

<div class="place">

### [Mixamo](https://www.mixamo.com)

Aufgenommene Bewegungen für Gehen, Laufen und Zielen.

</div>

<div class="place">

### [Poly Haven](https://polyhaven.com)

Texturen von Beton, Asphalt und Metall (CC0).

</div>

<div class="place">

### [BigSoundBank](https://bigsoundbank.com)

Aufnahmen von Regen, Donner und Meer von Joseph Sardin (CC0).

</div>

</div>

</div></section>

<section class="band deep"><div class="in">

<div class="two"><div>

## Fremde Modelle im Spiel

</div><div>

Bis unsere eigenen sie ersetzen, nutzt das Spiel diese Modelle unter CC BY 4.0. Wir haben sie verändert: in Teile zerlegt und mit Skelett versehen, beim Gabelstapler die Texturen zusammengefasst und neu getönt.

- [AR-15](https://sketchfab.com/3d-models/ar-15-8f566f036a87474b804c493397d0e3f3), IVA (@dxmhl)
- [SMG Kriss V](https://sketchfab.com/3d-models/smg-kriss-v-5d2a5e8bff1445a78aea42c8da7485d8), NanouJune
- [Forklift](https://sketchfab.com/3d-models/forklift-bdb03db7036e436286f4e2fd34c02a89), Arsen Ismailov

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

</div></div>

</div></section>
