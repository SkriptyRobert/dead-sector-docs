---
layout: page
title: Devlog
description: One developer, an AI as a colleague and scripts instead of manual work.
---

<section class="band steel"><div class="in">

# How the game is made

<p class="lead">One developer, an AI as a colleague and scripts instead of manual work. Here you can see what was made with what.</p>

</div></section>

<section class="band "><div class="in">

<article class="post"><div class="pic"><img src="/img/log_bow.jpg" alt="Code builds the harbour"></div><div>

## Code builds the harbour

The map is not put together by hand. A script in Blender makes the set of buildings, containers and cranes in metres, another builds the scene from it in Unity. If an alley should be wider, that is one number and a new build.

Checks walk through the scene after every build: whether every place has two ways in, whether stairs can be climbed and whether anything floats.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_ak.jpg" alt="Weapons after references"></div><div>

## Weapons after references

The first rifles looked like toys. The grip leaned the wrong way, the bolt was too long. What helped was measuring photographs of real weapons and fixing one part at a time.

Today every weapon has more than a hundred thousand triangles, markings of our own and shared mounts, so a sight from one fits another.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_hands.jpg" alt="Hands that hold"></div><div>

## Hands that hold

FPS Forge Kit, our add-on for Blender, computes the movement of the hands. Fingers close around the real shape of the weapon, and the same clips then work on a rifle, a shotgun and a pistol.

The skin looked like plastic at first. Less gloss, pores, veins, nails and dirt fixed it.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_soldiers.jpg" alt="Soldiers from one wardrobe"></div><div>

## Soldiers from one wardrobe

All three sides share one skeleton and the same movement. They differ only in what they wear, and every piece can be exchanged. Each piece is modelled twice: with every seam, and again lightly for the game. The detail then moves into a texture.

The trousers took several attempts. First they fitted like leggings, then the crotch sat too high. Now they hang like work trousers.

</div></article>

</div></section>

<section class="band fog"><div class="in">

## Tools that help

<div class="tools">

<div class="place">

### [FPS Forge Kit](https://skriptyrobert.github.io/fps-forge-kit-docs/)

Our add-on for Blender: hands, holds, parts and first person weapon animation.

</div>

<div class="place">

### Tactical Rig Forge Kit

Our add-on for characters: skeleton, weights, gear in slots and levels of detail. Not public yet.

</div>

<div class="place">

### [Claude Code](https://claude.com/claude-code)

The AI by Anthropic. It writes the scripts, models with them, checks the results and makes mistakes that we then fix together.

</div>

<div class="place">

### [Unity 6](https://unity.com)

The engine of the game, with the URP renderer.

</div>

<div class="place">

### [MCP for Unity](https://github.com/CoplayDev/unity-mcp)

Connects Claude to the open Unity editor.

</div>

<div class="place">

### [Blender](https://www.blender.org)

Models, cloth, baking of textures and export.

</div>

<div class="place">

### [Human Base Meshes](https://www.blender.org/download/demo-files/)

Bodies by Blender Studio (CC0) that the characters and hands start from.

</div>

<div class="place">

### [Mixamo](https://www.mixamo.com)

Recorded movement for walking, running and aiming.

</div>

<div class="place">

### [Poly Haven](https://polyhaven.com)

Textures of concrete, asphalt and metal (CC0).

</div>

<div class="place">

### [BigSoundBank](https://bigsoundbank.com)

Recordings of rain, thunder and sea by Joseph Sardin (CC0).

</div>

</div>

</div></section>

<section class="band deep"><div class="in">

<div class="two"><div>

## Models by others in the game

</div><div>

Until our own replace them, the game uses these models under CC BY 4.0. We changed them: cut into parts and rigged, the forklift with merged textures and a new tint.

- [AR-15](https://sketchfab.com/3d-models/ar-15-8f566f036a87474b804c493397d0e3f3), IVA (@dxmhl)
- [SMG Kriss V](https://sketchfab.com/3d-models/smg-kriss-v-5d2a5e8bff1445a78aea42c8da7485d8), NanouJune
- [Forklift](https://sketchfab.com/3d-models/forklift-bdb03db7036e436286f4e2fd34c02a89), Arsen Ismailov

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

</div></div>

</div></section>
