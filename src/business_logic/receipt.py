from PIL import Image, ImageDraw, ImageFont
from business_logic.purchase_builder import PurchaseData

def generate_receipt_image(
    purchase_data: PurchaseData, 
    company_name: str, 
    company_cnpj: str,
    compay_address: str, 
    filename: str
):
    width = 400
    line_height = 20
    margin = 10
    
    header_lines = 6 
    item_lines = len(purchase_data.items)
    footer_lines = 4
    
    height = (header_lines + item_lines + footer_lines) * line_height + 2 * margin

    image = Image.new('RGB', (width, height), color = 'white')
    drawing = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("Courier New.ttf", 14)
        try:
            font_bold = ImageFont.truetype("Courier New Bold.ttf", 14)
        except IOError:
            font_bold = font 
            
    except IOError:
        font = ImageFont.load_default()
        font_bold = font
        
    y_pos = margin
    
    drawing.text((width // 2, y_pos), "CUPOM FISCAL", fill=(0, 0, 0), font=font, anchor="mt")
    y_pos += line_height
    
    drawing.text((margin, y_pos), f"Data: {purchase_data.date}", fill=(0, 0, 0), font=font)
    y_pos += line_height
    
    customer_info = f"Cliente: {purchase_data.customer_name} - CPF: {purchase_data.customer_cpf}"
    drawing.text((margin, y_pos), customer_info, fill=(0, 0, 0), font=font)
    y_pos += line_height
    
    drawing.text((margin, y_pos), "-" * (width // (font.size // 2)), fill=(0, 0, 0), font=font)
    y_pos += line_height
    
    drawing.text((margin, y_pos), "PRODUTOS", fill=(0, 0, 0), font=font)
    drawing.text((width - margin, y_pos), "VALOR", fill=(0, 0, 0), font=font, anchor="ra")
    y_pos += line_height
    
    for item in purchase_data.items:
        product_text = f"{item['quantity']}x {item['name']}"
        value_text = f"R$ {item['total_value']:.2f}".replace('.', ',')
        
        drawing.text((margin, y_pos), product_text, fill=(0, 0, 0), font=font)
        drawing.text((width - margin, y_pos), value_text, fill=(0, 0, 0), font=font, anchor="ra")
        y_pos += line_height

    total_label = "TOTAL:"
    total_value_text = f"R$ {purchase_data.total:.2f}".replace('.', ',')
    
    drawing.text((margin, y_pos), total_label, fill=(0, 0, 0), font=font_bold)
    
    if font_bold == font:
        drawing.text((width - margin + 1, y_pos), total_value_text, fill=(0, 0, 0), font=font_bold, anchor="ra")
        drawing.text((width - margin, y_pos), total_value_text, fill=(0, 0, 0), font=font_bold, anchor="ra")
    else:
        drawing.text((width - margin, y_pos), total_value_text, fill=(0, 0, 0), font=font_bold, anchor="ra")
        
    y_pos += line_height

    y_pos += line_height // 2
    drawing.text((margin, y_pos), "=" * (width // (font.size // 2)), fill=(0, 0, 0), font=font)
    y_pos += line_height
    
    company_text = f"{company_name} - CNPJ: {company_cnpj}"
    drawing.text((width // 2, y_pos), company_text, fill=(0, 0, 0), font=font, anchor="mt")

    y_pos += line_height
    address_text = f"{compay_address}"
    drawing.text((width // 2, y_pos), address_text, fill=(0, 0, 0), font=font, anchor="mt")
    
    image.save(filename)
    print(f"Receipt generated: {filename}")