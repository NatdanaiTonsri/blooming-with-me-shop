from flask import Flask, render_template

app = Flask(__name__)

products = [
    {
        'name': 'ชุดการ์ดของขวัญ',
        'tag': 'ของขวัญพิเศษ',
        'description': 'การ์ดดีไซน์เรียบหรู พร้อมกล่องแพ็คสุดเก๋ เหมาะสำหรับมอบให้คนพิเศษ',
        'price': '฿390',
        'image': 'https://picsum.photos/seed/gift/720/540'
    },
    {
        'name': 'แก้วเซรามิกมินิมอล',
        'tag': 'เครื่องใช้ในบ้าน',
        'description': 'แก้วสีโทนอุ่น ดีไซน์เรียบง่ายใช้งานได้ทุกวัน พร้อมจัดส่งในกล่องกันกระแทก',
        'price': '฿290',
        'image': 'https://picsum.photos/seed/cup/720/540'
    },
    {
        'name': 'โปสเตอร์ตกแต่งผนัง',
        'tag': 'ตกแต่งบ้าน',
        'description': 'โปสเตอร์ลายอาร์ตแบบมินิมอล เติมบรรยากาศอบอุ่นให้มุมโปรดของคุณ',
        'price': '฿220',
        'image': 'https://picsum.photos/seed/poster/720/540'
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/products')
def products_page():
    return render_template('products.html', products=products)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
