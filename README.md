# Image Optimizer 📸

Jednoduchá aplikace pro optimalizaci velkých obrázků (JPG/PNG) na webovou velikost (~300 KB).

## 🌐 Webová Aplikace (Doporučeno)

**Vyzkoušejte online bez instalace:**
👉 **[https://miloscermak.github.io/foto](https://miloscermak.github.io/foto)** 👈

### Funkce webové verze:
- ✅ Drag & drop rozhraní
- ✅ Optimalizace probíhá ve vašem prohlížeči (soubory nikam neputují!)
- ✅ Hromadné zpracování obrázků
- ✅ Nastavitelná cílová velikost a rozměry
- ✅ Stažení ZIP archivu se všemi optimalizovanými obrázky
- ✅ Náhled před/po optimalizaci
- ✅ Funguje offline (PWA)

---

## 🐍 Python CLI Verze

### Funkce

- ✅ Optimalizace JPG a PNG obrázků
- ✅ Automatická komprese s cílovou velikostí ~300 KB
- ✅ Inteligentní změna velikosti pro velmi velké obrázky
- ✅ Podpora jednotlivých souborů i hromadného zpracování
- ✅ Zachování poměru stran
- ✅ Automatická konverze RGBA → RGB pro JPEG

### Instalace

#### 1. Nainstalujte Python 3.7+

#### 2. Nainstalujte závislosti

```bash
pip install -r requirements.txt
```

Nebo přímo:

```bash
pip install Pillow
```

### Použití CLI

#### Optimalizace jednoho obrázku

```bash
python optimize_images.py image.jpg
```

Vytvoří optimalizovaný soubor `image_optimized.jpg` ve stejné složce.

#### Optimalizace s vlastní výstupní cestou

```bash
python optimize_images.py image.jpg -o output.jpg
```

#### Optimalizace s vlastní cílovou velikostí

```bash
python optimize_images.py image.jpg -s 500
```

Optimalizuje na ~500 KB místo výchozích 300 KB.

#### Hromadné zpracování celé složky

```bash
python optimize_images.py -d /cesta/ke/slozce
```

Vytvoří podsložku `optimized` s optimalizovanými obrázky.

#### Hromadné zpracování s vlastním výstupem

```bash
python optimize_images.py -d /cesta/ke/vstupni/slozce -o /cesta/k/vystupni/slozce
```

### Příklady použití CLI

#### Příklad 1: Optimalizace fotografie z fotoaparátu

```bash
python optimize_images.py DSC_1234.JPG
```

```
Optimizing: DSC_1234.JPG
  Original size: 18432.5 KB
  Resized to: 2048x1365
  Optimized size: 287.3 KB
  Reduction: 98.4%
  Saved to: DSC_1234_optimized.JPG
```

#### Příklad 2: Zpracování celé složky s fotografiemi

```bash
python optimize_images.py -d ./photos
```

```
Found 15 images to optimize

[1/15]
Optimizing: photo1.jpg
  Original size: 12456.2 KB
  Optimized size: 295.8 KB
  Reduction: 97.6%
  Saved to: photo1.jpg

[2/15]
Optimizing: photo2.png
  Original size: 8932.1 KB
  Optimized size: 301.4 KB
  Reduction: 96.6%
  Saved to: photo2.jpg
...
```

#### Příklad 3: Vlastní cílová velikost pro sociální sítě

```bash
python optimize_images.py image.png -s 150 -o social_media.jpg
```

---

## 🔧 Technické Detaily

### Jak to funguje

1. **Načtení obrázku** - Otevře obrázek pomocí Pillow
2. **Konverze formátu** - Převede RGBA na RGB pokud je potřeba
3. **Změna velikosti** - Pokud je obrázek větší než 2048px, změní velikost
4. **Komprese** - Postupně snižuje kvalitu, dokud nedosáhne cílové velikosti
5. **Optimalizace** - Použije optimize flag pro další zmenšení

## Parametry

- `input` - Cesta k vstupnímu obrázku
- `-o, --output` - Cesta k výstupnímu souboru nebo složce
- `-d, --directory` - Zpracovat všechny obrázky ve složce
- `-s, --size` - Cílová velikost v KB (výchozí: 300)

## Podporované formáty

- **Vstup**: JPG, JPEG, PNG
- **Výstup**: JPG (doporučeno pro web), PNG

## Poznámky

- Obrázky větší než 2048px na delší straně jsou automaticky zmenšeny
- PNG soubory jsou často konvertovány na JPG pro lepší kompresi
- Transparentní pozadí je při konverzi na JPG nahrazeno bílou barvou
- Kvalita je dynamicky upravována pro dosažení cílové velikosti

## Licence

MIT

## Autor

Vytvořeno pomocí Claude Code
