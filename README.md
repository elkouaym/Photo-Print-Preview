# Photo-Print-Preview

Will the sun at the top of your photo survive a 15 × 10 cm print? Compare a centered edge-to-edge crop with a white-margin layout that keeps the whole picture. The percentage measures the area removed from the original. All image processing runs locally.

## Try the fictional photo

Use Python 3.12 and Pillow. In a terminal inside this folder run:

~~~sh
python -m pip install Pillow==13.0.0
python proof.py --out postcard
python proof.py --format 10x10 --out square
python -m unittest -v
~~~

Open crop.png and margins.png inside each new folder. On the postcard the crop cuts off the gold sun and the blue lake. White margins keep both. The square print keeps both without margins. To preview your own picture, run `python proof.py holiday.jpg --format 10x15 --out holiday-proof`. Use a fresh output folder each time. JPEG and PNG images are supported. The program applies the camera orientation and places transparent pixels over white.

The 400/600-pixel previews show proportions. Print-shop bleed, colour correction and custom crop positions can change the physical print.

## Sources and credits

[Pillow](https://github.com/python-pillow/Pillow) provides fit and pad under the [MIT-CMU licence](https://github.com/python-pillow/Pillow/blob/main/LICENSE). PIL by Fredrik Lundh and Secret Labs AB, Pillow by Jeffrey A. Clark and contributors. Install Pillow separately. [Release 13.0.0](https://github.com/python-pillow/Pillow/releases/tag/13.0.0), 16 October 2026.

[ImageMagick](https://github.com/ImageMagick/ImageMagick) inspired the comparison of resizing and cropping. [Release 7.1.2-36](https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-36), 16 November 2026. Its own [licence](https://github.com/ImageMagick/ImageMagick/blob/main/LICENSE) covers its software. This project contains original demonstration artwork and code and runs without ImageMagick.
