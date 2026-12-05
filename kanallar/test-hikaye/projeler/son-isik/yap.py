import json
import os
D=os.path.dirname(os.path.abspath(__file__))
K=json.load(open(D+'/ses/kelimeler.json'))
OFF={'p1':0.7,'p2':7.2,'p3':16.2,'p4':23.8,'p5':29.9,'p6':36.0,'p7':47.0,'p8':54.2}
def kz(pk,i,j,sb):  # pk kelimeleri i..j (dahil) -> (metin, sahneye göre zamanlar)
    w=K[pk][i:j+1]; return ' '.join(x[0] for x in w),[round(OFF[pk]+x[1]-sb,2) for x in w]
def kart(pk,i,j,sb,**a):
    m,z=kz(pk,i,j,sb); d=dict(tip='kart',metin=m,kelimeler=z,t=round(max(0.05,z[0]-0.35),2)); d.update(a); return d
S=[]
# S0 mektuplar 0-7
sb=0; m,z=kz('p1',0,10,sb)
S.append(dict(tip='mektup',dur=7.0,giris_karartma=True,yon='zoom-in',kagitlar=[
  dict(x=330,y=200,w=700,h=500,aci=-7,satirlar=['Sevgili Nesrin,','Bu akşam da fenerin','ışığını gördüm uzaktan...'],imza='— Halil',boyut=50,giris=0.0),
  dict(x=880,y=260,w=720,h=520,aci=5,satirlar=['Canım karım,','Işığın yandıkça','yolumu hep bulurum.','Yakında dönüyorum.'],boyut=50,giris=0.25,kurdele=True)],
  ekler=[dict(tip='isik',t=0,x=1500,y=980,r=900,guc=.55,titreme=.18,renk='255,150,60'),
         dict(tip='perde',t=0,yon='alt',guc=.6),
         kart('p1',0,10,sb,konum='orta-alt',genislik=1300,stil='cam',vurgu=['kırk','yıllık','mektupları'],metin_boyut=46)]))
# S1 Nesrin feneri yakıyor 7-11
sb=7.0
S.append(dict(tip='foto',dur=4.0,gorsel='medya/i3.png',yon='zoom-in',ekler=[
  dict(tip='isik',t=0,x=1530,y=300,r=260,guc=.6,titreme=.2,bagli=True,yanik=[[0.75,99]]),
  dict(tip='perde',t=0,yon='alt',guc=.55),
  dict(kart('p2',0,7,sb,konum='sol-alt',genislik=900,vurgu=['kırk','yıl'],kicker='40 yıl'))]))
# S2 fener uzak 11-16
sb=11.0
S.append(dict(tip='foto',dur=5.0,gorsel='medya/i2.png',yon='zoom-out',ekler=[
  dict(tip='isik',t=0,x=1543,y=262,r=150,guc=.8,titreme=.1,bagli=True),
  dict(tip='huzme',t=0,x=1543,y=262,aci=182,aci_hiz=-3,uzunluk=1500,acilim=5,guc=.35,bagli=True),
  dict(tip='perde',t=0,yon='sol',guc=.45),
  kart('p2',8,11,sb,konum='sol',stil='yalin',boyut=78,metin_boyut=72,genislik=900,vurgu=['tek','başına'])]))
# S3 fırtına 16-23.4
sb=16.0
S.append(dict(tip='foto',dur=7.4,gorsel='medya/i4.png',yon='zoom-in',ekler=[
  dict(tip='yagmur',t=0,yogunluk=320,opaklik=.3),
  dict(tip='simsek',anlar=[0.02,3.3],guc=.8),
  dict(tip='perde',t=0,yon='sol',guc=.4),
  kart('p3',0,4,sb,konum='sol-ust',genislik=760,kicker='Bir kasım gecesi',bitis=3.2),
  kart('p3',5,11,sb,konum='sol-ust',genislik=780,vurgu=['söndürdü'],giris='pop')]))
# S4 tekne karanlıkta 23.4-29.6
sb=23.4
S.append(dict(tip='foto',dur=6.2,gorsel='medya/i4.png',kadraj=dict(x=30,y=85,s=1.5),filtre='brightness(.55) saturate(.8)',yon='pan-sag',ekler=[
  dict(tip='yagmur',t=0,yogunluk=260,opaklik=.25),
  dict(tip='isik',t=0.6,yol=[[0.6,520,610],[6.2,980,700]],r=70,guc=.95,titreme=.35,renk='255,200,110'),
  dict(tip='isik',t=0.6,yol=[[0.6,520,640],[6.2,980,730]],r=220,guc=.25,titreme=.35,renk='255,180,90'),
  kart('p4',0,8,sb,konum='sag-ust',genislik=780,vurgu=['kayalara'],ikon='unlem')]))
# S5 kandil yanıp sönüyor 29.6-35.8
sb=29.6; w=K['p5']; T=lambda i:round(OFF['p5']+w[i][1]-sb,2)
S.append(dict(tip='foto',dur=6.2,gorsel='medya/i3.png',kadraj=dict(x=72,y=44,s=1.9),yon='sabit',filtre='brightness(.8)',ekler=[
  dict(tip='perde',t=T(3),bitis=T(6)-.1,yon='tam',guc=.55),
  dict(tip='perde',t=T(8),yon='tam',guc=.6),
  dict(tip='golge',t=0,x=1485,y=425,r=150,guc=.95,yanik=[[0,T(3)],[T(6),T(8)]]),
  dict(tip='isik',t=0,x=1485,y=425,r=380,guc=.7,titreme=.3,yanik=[[0,T(3)],[T(6),T(8)]]),
  dict(tip='karusel',t=T(1)-.4,y=700,x=140,kart_genislik=560,kartlar=[
    dict(t=T(1)-.4,baslik='Yaktı.'),dict(t=T(3)-.2,baslik='Söndü.',vurgu=['Söndü']),
    dict(t=T(6)-.3,baslik='Bir daha yaktı…'),dict(t=T(8)-.2,baslik='Yine söndü.',vurgu=['söndü'])])]))
# S6 sandık / mektuplar 35.8-41.9
sb=35.8
S.append(dict(tip='mektup',dur=6.1,yon='zoom-in',kagitlar=[
  dict(x=180,y=160,w=640,h=470,aci=-10,satirlar=['Nesrin\'im,','Fırtına dinince','limana döneceğim.'],boyut=48,giris=0),
  dict(x=640,y=120,w=680,h=500,aci=3,satirlar=['Her gece fenere bak,','ben de oradan','sana bakıyorum.'],imza='— H.',boyut=48,giris=.2),
  dict(x=1120,y=230,w=640,h=480,aci=9,satirlar=['Sevgili karım,','Işığın yandıkça','kaybolmam ben.'],boyut=48,giris=.4,kurdele=True)],
  ekler=[dict(tip='isik',t=0,x=960,y=1080,r=1000,guc=.45,titreme=.2,renk='255,150,60'),
    dict(tip='perde',t=0,yon='alt',guc=.6),
    kart('p6',2,7,sb,konum='orta-alt',genislik=1200,vurgu=['kocasının'],kicker='Sandıkta')]))
# S7 yanma 41.9-46.8
sb=41.9; t_ates=round(OFF['p6']+K['p6'][15][1]-sb,2)
S.append(dict(tip='mektup',dur=4.9,yon='zoom-in',kagitlar=[
  dict(x=900,y=200,w=800,h=560,aci=-3,satirlar=['Sevgili Nesrin,','Işığın yandıkça','yolumu hep bulurum.','Beni bekle.'],imza='— Halil',boyut=56,giris=-1,
       yanma=dict(t=t_ates-1.2,sure=4.0,x=95,y=100,son=.75))],
  ekler=[dict(tip='isik',t=t_ates-1.4,x=1640,y=790,r=700,guc=.9,titreme=.25,renk='255,140,50'),
    dict(tip='kivilcim',t=t_ates-1.2,x=1590,y=790,genislik=500,adet=70,yukseklik=600),
    kart('p6',8,16,sb,konum='sol-ust',genislik=760,vurgu=['ateşe'])]))
# S8 ışık denize uzanıyor 46.8-53.6
sb=46.8; w=K['p7']; T=lambda i:round(OFF['p7']+w[i][1]-sb,2)
S.append(dict(tip='foto',dur=6.8,gorsel='medya/i2.png',yon='zoom-in',filtre='brightness(.5) saturate(.75)',ekler=[
  dict(tip='yagmur',t=0,yogunluk=160,opaklik=.18),
  dict(tip='isik',t=0,x=1543,y=262,r=260,guc=1.0,titreme=.15,bagli=True),
  dict(tip='huzme',t=0.2,x=1543,y=262,aci=176,aci_hiz=-2.2,uzunluk=1700,acilim=6,guc=.6,bagli=True,buyu=dict(t=T(2),sure=1.6)),
  dict(tip='isik',t=0,yol=[[0,520,640],[T(6),640,660],[6.8,420,700]],r=60,guc=.9,titreme=.3,renk='255,200,110'),
  kart('p7',0,4,sb,konum='sol-ust',genislik=720,bitis=T(7)-.3),
  dict(kart('p7',5,10,sb,konum='sol-alt',genislik=900,stil='vurgu',vurgu=['SON'],metin_boyut=58,giris='pop'))]))
# S9 sabah liman 53.6-58.0
sb=53.6
S.append(dict(tip='foto',dur=4.4,gorsel='medya/i2.png',yon='zoom-out',filtre='brightness(1.2) saturate(1.15) sepia(.2) hue-rotate(-8deg)',giris_karartma=True,ekler=[
  dict(tip='perde',t=0,yon='sol',guc=.35),
  kart('p8',0,6,sb,konum='sol',genislik=760,kicker='Sabah')]))
# S10 yarısı yanmış mektup 58-63.6
sb=58.0
S.append(dict(tip='mektup',dur=5.6,yon='zoom-in',arkaplan='medya/i2.png',parlaklik=.55,kagitlar=[
  dict(x=620,y=140,w=700,h=520,aci=-4,satirlar=['Sevgili Nesrin,','Işığın yandıkça','yolumu hep bulurum.','Işığını hiç söndürme.'],boyut=52,giris=0,
       yanma=dict(t=-1,sure=0,x=100,y=100,bas=.28))],
  ekler=[kart('p8',7,16,sb,konum='orta-alt',genislik=1250,vurgu=['yarısı','yanmış'])]))
# S11 cümle yakın 63.6-72.5
sb=63.6; w=K['p8']; T=lambda i:round(OFF['p8']+w[i][1]-sb,2)
S.append(dict(tip='mektup',dur=8.9,yon='zoom-in',son_karartma=True,arkaplan='medya/i2.png',parlaklik=.35,kagitlar=[
  dict(x=210,y=170,w=1500,h=740,aci=-2,ic=80,satirlar=[dict(metin='...yolumu hep bulurum.',boyut=70),dict(metin='Işığını hiç söndürme.',boyut=118,okuma=[T(22),T(22)+.5,T(23),T(24)],vurgu=['söndürme'])],boyut=70,giris=-1,
       yanma=dict(t=-1,sure=0,x=100,y=100,bas=.3))],
  ekler=[dict(tip='isik',t=T(22)-.2,x=1100,y=600,r=900,guc=.35,titreme=.08,renk='255,190,110')]))
json.dump(dict(cikti_adi='son-isik.mp4',sahneler=S,ses_katmani=json.load(open(D+'/ses_katmani.json'))),open(D+'/sahneler.json','w'),ensure_ascii=False,indent=1)
print(sum(s['dur'] for s in S))
