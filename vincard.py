import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas


def create_vin_plate(filename, phone_number):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    card_width, card_height = 100 * mm, 90 * mm
    start_x, start_y = 20 * mm, height - card_height - 20 * mm

    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(1)
    c.rect(start_x, start_y, card_width, card_height)

    vin_w, vin_h = 70 * mm, 10 * mm
    vin_x, vin_y = start_x + 15 * mm, start_y + 50 * mm

    c.setFillColorRGB(0, 0, 0)
    c.rect(
        start_x,
        vin_y - 10 * mm,
        card_width,
        card_height - (vin_y - 10 * mm - start_y),
        fill=1,
        stroke=0,
    )

    c.setFillColorRGB(1, 1, 1)
    font_size = 26
    c.setFont("Helvetica-Bold", font_size)

    text_width = c.stringWidth(phone_number, "Helvetica-Bold", font_size)
    text_x = vin_x + (vin_w - text_width) / 2
    text_y = vin_y + (vin_h - font_size * 0.6) / 2

    c.drawString(text_x, text_y, phone_number)

    c.setStrokeColorRGB(1, 1, 1)
    c.setLineWidth(1)
    c.setDash([3, 3])
    fold_y = start_y + card_height - 10 * mm
    c.line(start_x, fold_y, start_x + card_width, fold_y)
    c.setDash([])

    repo_url = "https://github.com/yychyo/vincard"
    c.setFillColorRGB(0, 0, 0)
    url_font_size = 8
    c.setFont("Helvetica", url_font_size)

    url_width = c.stringWidth(repo_url, "Helvetica", url_font_size)
    url_x = start_x + (card_width - url_width) / 2
    url_y = start_y + 3 * mm

    c.drawString(url_x, url_y, repo_url)

    c.showPage()
    c.save()


if __name__ == "__main__":
    create_vin_plate(sys.argv[1], sys.argv[2])
