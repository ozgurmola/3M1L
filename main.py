from flask import Flask
import random
app = Flask(__name__)
facts_list =[
    "Teknolojik bağımlılıktan mustarip olan çoğu kişi, kendilerini şebeke kapsama alanı dışında bulduklarında veya cihazlarını kullanamadıkları zaman yoğun stres yaşarlar.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.",
    "Elon Musk ayrıca sosyal ağların düzenlenmesini ve kullanıcıların kişisel verilerinin korunmasını savunmaktadır. Sosyal ağların hakkımızda büyük miktarda bilgi topladığını ve bu bilgilerin daha sonra düşüncelerimizi ve davranışlarımızı manipüle etmek için kullanılabileceğini iddia ediyor.",
    "Elon Musk, sosyal ağların içeriği görüntülemek için mümkün olduğunca fazla zaman harcamamız için bizi platformun içinde tutmak üzere tasarlandığını iddia ediyor."
]

@app.route("/")
def hello_world():
    return f'<p>{random.choice(facts_list)}<p>'


@app.route("/ozgur")
def ozgur():
    return "<h1>Kodlama yapmak güfzel </h1>"

@app.route("/secret")
def secret():

    return "<h1> Ağzı var konuşmaz,Yatağı var uyumaz,Ayağı var yürümez</h1>"
    "<h1>bu bilmecenin cevabı nedir</h1> "
app.run(debug=True)