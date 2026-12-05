import unittest

from PIL import ImageChops
from proof import FORMATS, layouts, sample


class PrintTests(unittest.TestCase):
    def test_landscape(self):
        crop, margins, loss = layouts(sample(), FORMATS["15x10"])
        self.assertEqual(crop.size, (600, 400))
        self.assertEqual(margins.size, crop.size)
        self.assertAlmostEqual(loss, 100 / 3)
        self.assertNotIn((255, 215, 0), [color for count, color in crop.getcolors(600 * 400)])
        self.assertEqual(margins.getpixel((300, 35)), (255, 215, 0))
        self.assertEqual(margins.getpixel((10, 200)), (255, 255, 255))

    def test_square(self):
        crop, margins, loss = layouts(sample(), FORMATS["10x10"])
        self.assertEqual(loss, 0)
        self.assertIsNone(ImageChops.difference(crop, margins).getbbox())

    def test_portrait(self):
        crop, margins, loss = layouts(sample(), FORMATS["10x15"])
        self.assertEqual(crop.size, (400, 600))
        self.assertAlmostEqual(loss, 100 / 3)
        self.assertEqual(margins.getpixel((200, 10)), (255, 255, 255))
