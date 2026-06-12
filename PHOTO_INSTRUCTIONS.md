# 📸 HOW TO ADD PHOTOS TO YOUR WEBSITE

## 🏠 HERO SLIDESHOW (Home Page - 5 Photos)

### Step 1: Prepare Your Photos
- Create 5 high-quality photos that represent your business
- Recommended size: **1920px wide × 1080px tall** (or similar 16:9 ratio)
- File format: **JPG** (recommended) or PNG
- Suggested filenames: `photo1.jpg`, `photo2.jpg`, `photo3.jpg`, `photo4.jpg`, `photo5.jpg`

### Step 2: Add Photos to Folder
1. Go to folder: `static/img/hero/`
2. If this folder doesn't exist, **create it** inside `static/img/`
3. Copy your 5 photos into this folder

### Step 3: Update Website Code
1. Open file: `templates/index.html`
2. Find this section (around line 29-33):
```html
.hero-slide-1 { background-image: linear-gradient(rgba(0,0,0,0.55),rgba(0,0,0,0.55)), url("{{ url_for('static', filename='img/hero/photo1.jpg') }}"); }
.hero-slide-2 { background-image: linear-gradient(rgba(0,0,0,0.55),rgba(0,0,0,0.55)), url("{{ url_for('static', filename='img/hero/photo2.jpg') }}"); }
.hero-slide-3 { background-image: linear-gradient(rgba(0,0,0,0.55),rgba(0,0,0,0.55)), url("{{ url_for('static', filename='img/hero/photo3.jpg') }}"); }
.hero-slide-4 { background-image: linear-gradient(rgba(0,0,0,0.55),rgba(0,0,0,0.55)), url("{{ url_for('static', filename='img/hero/photo4.jpg') }}"); }
.hero-slide-5 { background-image: linear-gradient(rgba(0,0,0,0.55),rgba(0,0,0,0.55)), url("{{ url_for('static', filename='img/hero/photo5.jpg') }}"); }
```
3. If your filenames are different, update the file paths to match
4. **Example**: If your photo is named `banner1.jpg`, change:
   - FROM: `'img/hero/photo1.jpg'`
   - TO: `'img/hero/banner1.jpg'`

✅ **That's it!** Your home page now shows your 5 photos in a rotating slideshow.

---

## 📦 PRODUCT PHOTOS (Each Product - 3 to 4 Photos)

### Step 1: Prepare Your Product Photos
- Take 3-4 photos of each product from different angles
- Recommended size: **1000px × 1000px** (square works best)
- File format: **JPG** or PNG
- Clean background (white background is ideal for products)

### Step 2: Add Photos to Product Folder
1. Go to folder: `static/img/products/`
2. Add your product photos with clear filenames
   - Example: `cables-wires-1.jpg`, `cables-wires-2.jpg`, `cables-wires-3.jpg`

### Step 3: Connect Photos to Products
1. Open file: `app.py`
2. Find the product you want to update (search for the product name)
3. Look for the `imgs` field. **Example** (around line 25):
```python
'light-fittings': {
    'title': 'Light Fittings & Luminaires',
    'imgs': ['light-fittings.jpg', 'lighting-control.jpg', 'lamps.jpg', 'solar-led.jpg'],
    'img': 'light-fittings.jpg',
    ...
}
```

4. Update the `imgs` list with your photo filenames:
```python
'imgs': ['cables-wires-1.jpg', 'cables-wires-2.jpg', 'cables-wires-3.jpg'],
```

### Step 4: What if a product doesn't have `imgs`?
If a product only has `img`, add the `imgs` field:

**BEFORE:**
```python
'wiring-accessories': {
    'title': 'Wiring Accessories',
    'icon': '🔧',
    'img': 'wiring-accessories.jpg',
    ...
}
```

**AFTER:**
```python
'wiring-accessories': {
    'title': 'Wiring Accessories',
    'icon': '🔧',
    'imgs': ['wiring-accessories-1.jpg', 'wiring-accessories-2.jpg', 'wiring-accessories-3.jpg'],
    'img': 'wiring-accessories-1.jpg',
    ...
}
```

✅ **Perfect!** Now when someone clicks on that product, they'll see your photos in a rotating slideshow.

---

## 🎯 HOW THE PRODUCT PHOTOS DISPLAY

- **First photo** shows when product list loads
- **All photos** rotate automatically in a slideshow on the product detail page
- **Dots** at bottom let users click to jump to specific photos
- **Images fit nicely** - they scale automatically to fill the display area
- **Works on mobile** - photos adjust for all screen sizes

---

## 📝 QUICK REFERENCE

### File Structure After Adding Photos:
```
asquare_updated/
├── static/
│   └── img/
│       ├── hero/
│       │   ├── photo1.jpg  ← New folder with your 5 home page photos
│       │   ├── photo2.jpg
│       │   ├── photo3.jpg
│       │   ├── photo4.jpg
│       │   └── photo5.jpg
│       └── products/
│           ├── cables-wires-1.jpg  ← Your product photos
│           ├── cables-wires-2.jpg
│           ├── cables-wires-3.jpg
│           └── ... (other product photos)
├── templates/
│   └── index.html  ← Edit hero slideshow image paths here
├── app.py  ← Edit product image lists here
└── ...
```

---

## ❓ TROUBLESHOOTING

### Photos not showing?
1. Check the folder path is correct (must be in `static/img/`)
2. Check filenames match exactly (case-sensitive on Linux servers)
3. Make sure files are JPG or PNG format
4. Check for typos in `index.html` and `app.py`

### Photos look stretched or cut off?
- Photos are set to fit the container automatically
- For best results, use square photos (1000×1000) for products
- For hero, use landscape photos (1920×1080 or similar 16:9 ratio)

### Want to change the slideshow speed?
- In `index.html`, find this line: `setInterval(function() { goToSlide(...), 4000);`
  - **4000** = 4 seconds per slide
  - Change to **5000** for 5 seconds, etc.

---

## 🎨 Additional Customization

### Change the dark overlay on hero photos
In `index.html`, find the gradient color values. Currently: `rgba(0,0,0,0.55)` (55% dark)
- Change `0.55` to `0.3` for lighter overlay
- Change to `0.8` for darker overlay

### Resize the hero slideshow height
In `index.html`, find: `.hero { height: 480px; }`
- Change **480** to your preferred height in pixels

---

**Need help?** Check that you've followed all steps, then verify folder names and file paths match exactly!
