---
layout: page
title: Deník vývoje
description: Jeden vývojář, umělá inteligence jako spolupracovník a skripty místo ruční práce.
---

<section class="band steel"><div class="in">

# Jak hra vzniká

<p class="lead">Jeden vývojář, umělá inteligence jako spolupracovník a skripty místo ruční práce. Tady je vidět, co čím vzniklo.</p>

</div></section>

<section class="band "><div class="in">

<article class="post"><div class="pic"><img src="/img/log_bow.jpg" alt="Přístav staví kód"></div><div>

## Přístav staví kód

Mapa není ručně poskládaná. Stavebnici budov, kontejnerů a jeřábů vyrobí skript v Blenderu v metrech, druhý skript z ní v Unity postaví scénu. Když se změní šířka uličky, je to jedno číslo a nová stavba.

Po každé stavbě projdou scénu kontroly: jestli vedou na každé místo dvě cesty, jestli se dá projít schodištěm a jestli nic nevisí ve vzduchu.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_ak.jpg" alt="Zbraně podle předloh"></div><div>

## Zbraně podle předloh

První verze pušek vypadaly jako hračky. Rukojeť měla špatný sklon, závěr byl moc dlouhý. Pomohlo měřit fotografie skutečných zbraní a opravovat po jednom dílu.

Dnes má každá zbraň přes sto tisíc trojúhelníků, vlastní značení a stejné úchyty, takže optika z jedné sedne na druhou.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_hands.jpg" alt="Ruce, které drží"></div><div>

## Ruce, které drží

Pohyby rukou počítá FPS Forge Kit, náš doplněk do Blenderu. Prsty se skládají kolem skutečného tvaru zbraně a stejné klipy pak fungují na pušce, brokovnici i pistoli.

Kůže byla nejdřív jako z plastu. Pomohlo ubrat lesk, přidat póry, žilky, nehty a špínu.

</div></article>

<article class="post"><div class="pic"><img src="/img/log_soldiers.jpg" alt="Vojáci z jedné skříně"></div><div>

## Vojáci z jedné skříně

Všechny tři strany mají stejnou kostru a stejné pohyby. Liší se jen tím, co mají na sobě, a každou věc jde vyměnit. Každý kus se modeluje dvakrát: s každým švem a znovu lehce pro hru. Detaily se pak přenesou do textury.

Kalhoty jsme šili několikrát. Poprvé byly jako legíny, potom měly rozkrok moc vysoko. Teď visí jako pracovní kalhoty.

</div></article>

</div></section>

<section class="band fog"><div class="in">

## Nástroje, které pomáhají

<div class="tools">

<div class="place">

### [FPS Forge Kit](https://skriptyrobert.github.io/fps-forge-kit-docs/)

Náš doplněk do Blenderu: ruce, úchopy, díly a animace zbraní z první osoby.

</div>

<div class="place">

### Tactical Rig Forge Kit

Náš doplněk na postavy: kostra, váhy, výstroj ve slotech a úrovně detailu. Zatím není veřejný.

</div>

<div class="place">

### [Claude Code](https://claude.com/claude-code)

Umělá inteligence od Anthropic. Píše skripty, modeluje jimi, kontroluje výsledky a dělá chyby, které pak spolu opravujeme.

</div>

<div class="place">

### [Unity 6](https://unity.com)

Engine hry s vykreslováním URP.

</div>

<div class="place">

### [MCP for Unity](https://github.com/CoplayDev/unity-mcp)

Spojuje Claude s otevřeným editorem Unity.

</div>

<div class="place">

### [Blender](https://www.blender.org)

Modely, látky, zapékání textur a export.

</div>

<div class="place">

### [Human Base Meshes](https://www.blender.org/download/demo-files/)

Těla od Blender Studia (CC0), na kterých postavy a ruce začínají.

</div>

<div class="place">

### [Mixamo](https://www.mixamo.com)

Nahrané pohyby pro chůzi, běh a míření postav.

</div>

<div class="place">

### [Poly Haven](https://polyhaven.com)

Textury betonu, asfaltu a kovu (CC0).

</div>

<div class="place">

### [BigSoundBank](https://bigsoundbank.com)

Nahrávky deště, hromu a moře od Josepha Sardina (CC0).

</div>

</div>

</div></section>

<section class="band deep"><div class="in">

<div class="two"><div>

## Cizí modely ve hře

</div><div>

Než je nahradí naše vlastní, jsou ve hře tyto modely pod licencí CC BY 4.0. Upravili jsme je: rozřezané na díly, vybavené kostrou, u vozíku změněné textury a barva.

- [AR-15](https://sketchfab.com/3d-models/ar-15-8f566f036a87474b804c493397d0e3f3), IVA (@dxmhl)
- [SMG Kriss V](https://sketchfab.com/3d-models/smg-kriss-v-5d2a5e8bff1445a78aea42c8da7485d8), NanouJune
- [Forklift](https://sketchfab.com/3d-models/forklift-bdb03db7036e436286f4e2fd34c02a89), Arsen Ismailov

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

</div></div>

</div></section>
