# Karmaşık sayılar, faz ve Euler bağıntısı

> Bu not, karmaşık sayılara hiç aşina olmayan bir okuyucu için yazılmıştır. Kuantum bilişimde kullanılan genlik, olasılık, faz ve girişim kavramları burada, gerçek hesaplamalarla birlikte açıklanır.

## 1. Gerçek sayılar neden tek başına yetmiyor?

Gerçek sayılar sayı doğrusunda gösterilir: \(-3,-1,0,1/2,\pi,\sqrt5\) gibi. Bu sayı kümesinde toplama, çıkarma, çarpma ve sıfırdan farklı sayılara bölme yapılabilir. Ancak gerçek sayılarla

\[
x^2=-1
\]

denkleminin çözümü yoktur. Gerçek sayıların karesi negatif olamaz.

Bu durumu genişletebilmek için yeni bir sayı tanımlanır:

\[
i^2=-1.
\]

Buradaki \(i\), "imajiner birim"dir. Böylece \(x^2=-1\) denkleminin iki çözümü vardır:

\[
x=i\quad\text{ve}\quad x=-i,
\]

çünkü \((-i)^2=(-1)^2i^2=i^2=-1\).

Bu işlem yeni bir sembol eklemekten ibaret değildir. Genişletilmiş küme, gerçek sayıları içeren ve toplama-çarpma kurallarını koruyan bir sayı sistemidir.

## 2. Karmaşık sayının biçimi

Bir karmaşık sayı

\[
z=a+bi
\]

biçiminde yazılır. \(a,b\in\mathbb R\)'dir.

- \(a=\operatorname{Re}(z)\): gerçek kısım
- \(b=\operatorname{Im}(z)\): sanal kısım

“Sanal kısım” \(b\)'dir, \(bi\) değildir.

Örnekler:

\[
z_1=3+4i:\quad \operatorname{Re}(z_1)=3,\quad \operatorname{Im}(z_1)=4
\]

\[
z_2=-2-i:\quad \operatorname{Re}(z_2)=-2,\quad \operatorname{Im}(z_2)=-1
\]

\[
z_3=5:\quad \operatorname{Re}(z_3)=5,\quad \operatorname{Im}(z_3)=0
\]

\[
z_4=-7i:\quad \operatorname{Re}(z_4)=0,\quad \operatorname{Im}(z_4)=-7
\]

Bütün gerçek sayılar karmaşıktır. Gerçek sayıların kümesi karmaşık sayıların alt kümesidir.

## 3. Karmaşık düzlem

Karmaşık sayıyı iki eksenli bir düzlemde görebiliriz:

- yatay eksen gerçek kısım,
- dikey eksen sanal kısım.

\[
z=a+bi\quad\Longleftrightarrow\quad (a,b)
\]

Örneğin \(3+4i\), \((3,4)\) noktasına karşılık gelir. Bu harita gerçek sayıyı tek eksenli sayı doğrusundan iki eksenli düzleme dönüştürür.

Karmaşık sayılar hem cebirsel nesnedir hem de düzlemde bir noktadır veya orijinden o noktaya çizilen bir ok olarak gösterilebilir.

## 4. Karmaşık sayılarda eşitlik

İki karmaşık sayı, gerçek ve sanal kısımları ayrı ayrı eşitse eşittir:

\[
a+bi=c+di
\quad\Longleftrightarrow\quad
a=c\ \text{ve}\ b=d.
\]

Örnek:

\[
2+3i=x+yi
\]

ise \(x=2\) ve \(y=3\) olur.

Eşitlik kuralı, toplama kuralından ayrı bir kuraldır.

## 5. Toplama ve çıkarma

Gerçek kısımlar birbirine, sanal kısımlar birbirine eklenir:

\[
(a+bi)+(c+di)=(a+c)+(b+d)i.
\]

Örneğin:

\[
(2+3i)+(1-4i)
=(2+1)+(3-4)i
=3-i.
\]

Çıkarma:

\[
(a+bi)-(c+di)=(a-c)+(b-d)i.
\]

Örnek:

\[
(5+2i)-(1+7i)
=(5-1)+(2-7)i
=4-5i.
\]

Koordinat örneğiyle benzerliği görülebilir:

\[
(2,3)+(1,-4)=(3,-1).
\]

## 6. \(i\)'nin kuvvetleri

Temel kuvvetler:

\[
i^1=i
\]

\[
i^2=-1
\]

\[
i^3=i^2i=(-1)i=-i
\]

\[
i^4=i^2i^2=(-1)(-1)=1
\]

Dört adımda döngü yeniden başlar:

\[
i^0=1,\ i^1=i,\ i^2=-1,\ i^3=-i,\ i^4=1,\ i^5=i,\ldots
\]

Üsü 4'e böleriz. Kalan sonucu belirler:

- kalan 0 ise \(1\),
- kalan 1 ise \(i\),
- kalan 2 ise \(-1\),
- kalan 3 ise \(-i\).

Örnek:

\[
i^{26}=i^2=-1
\]

çünkü 26'nın 4'e bölümünden kalan 2'dir.

\[
i^{103}=i^3=-i
\]

çünkü 103'ün 4'e bölümünden kalan 3'tür.

## 7. Skaler çarpma

Gerçek bir sayı ile çarpmak her iki bileşeni de büyütür veya küçültür:

\[
c(a+bi)=ca+(cb)i.
\]

Örnekler:

\[
3(2-i)=6-3i
\]

\[
-2(1+4i)=-2-8i
\]

Negatif bir sayı, karmaşık sayıyı düzlemde ters yöne çevirmeye karşılık gelir.

## 8. İki karmaşık sayının çarpımı

Normal dağıtma özelliğini kullanırız; sonra \(i^2=-1\) yerine koyulur:

\[
(a+bi)(c+di)
=ac+adi+bci+bdi^2
=(ac-bd)+(ad+bc)i.
\]

Örnek:

\[
(2+3i)(1-2i)
\]

adımlar:

\[
=2-4i+3i-6i^2
\]

\[
=2-i-6(-1)
\]

\[
=8-i.
\]

Başka bir örnek:

\[
(1+i)^2
=1+2i+i^2
=1+2i-1
=2i.
\]

Çarpım sırasında \((1+i)^2=1+i^2\) denmemelidir; dağıtma sonucu ortadaki \(2i\) terimini unutmak yanlışlık olur.

## 9. Eşlenik

Bir karmaşık sayının eşleniği, sanal kısmının işareti değiştirilerek elde edilir:

\[
\overline{a+bi}=a-bi.
\]

Örnekler:

\[
\overline{3+4i}=3-4i
\]

\[
\overline{-2+i}=-2-i
\]

\[
\overline{5}=5
\]

\[
\overline{-6i}=6i
\]

Bir sayıyı eşleniğiyle çarparsak:

\[
(a+bi)(a-bi)
=a^2+b^2.
\]

Neden \(-b^2i^2=+b^2\) olduğuna dikkat etmek gerekir.

Örnek:

\[
(3+4i)(3-4i)
=9-12i+12i-16i^2
=9+16
=25.
\]

Eşlenik kuralları:

\[
\overline{z+w}=\overline z+\overline w
\]

\[
\overline{zw}=\overline z\,\overline w
\]

\[
\overline{\overline z}=z
\]

## 10. Modül: büyüklük

Karmaşık sayının modülü, karmaşık düzlemde orijine uzaklıktır:

\[
|a+bi|=\sqrt{a^2+b^2}.
\]

Örnek:

\[
|3+4i|=\sqrt{3^2+4^2}=5.
\]

Bu, \((3,4)\) noktasının orijinden uzaklığıdır. Başka örnekler:

\[
|-2+i|=\sqrt{(-2)^2+1^2}=\sqrt5
\]

\[
|i|=\sqrt{0^2+1^2}=1
\]

\[
|-7|=|-7+0i|=7
\]

Önemli bağ:

\[
z\overline z=|z|^2.
\]

Örneğin:

\[
(3+4i)(3-4i)=25=|3+4i|^2.
\]

Modül negatif olamaz. Bir karmaşık sayının modülü sıfırsa sayı sıfırdır.

Modüller hakkında yararlı kurallar:

\[
|zw|=|z||w|
\]

\[
\left|\frac zw\right|=\frac{|z|}{|w|}\quad(w\ne0)
\]

\[
|z^n|=|z|^n
\]

## 11. Karmaşık sayılarda bölme

Payda karmaşıksa, pay ve paydayı paydanın eşleniğiyle çarpmak paydanın gerçek olmasını sağlar:

\[
\frac zw=\frac{z\overline w}{w\overline w}
=\frac{z\overline w}{|w|^2}.
\]

Yalnızca \(w\ne0\) için işlem tanımlıdır.

Örnek:

\[
\frac{1+2i}{3-i}.
\]

Paydanın eşleniği \(3+i\)'dir:

\[
\frac{(1+2i)(3+i)}{(3-i)(3+i)}.
\]

Pay:

\[
(1+2i)(3+i)=3+i+6i+2i^2=1+7i.
\]

Payda:

\[
(3-i)(3+i)=9-i^2=10.
\]

Sonuç:

\[
\frac{1+2i}{3-i}=\frac{1+7i}{10}
=\frac1{10}+\frac7{10}i.
\]

Kontrol:

\[
(3-i)\left(\frac1{10}+\frac7{10}i\right)
=\frac{3-i+21i-7i^2}{10}
=\frac{10+20i}{10}
=1+2i.
\]

## 12. Kutupsal biçim

Kartezyen biçim \(z=a+bi\)'yi kullandık. Karmaşık sayıyı kutupsal biçimde de yazabiliriz:

\[
z=r(\cos\theta+i\sin\theta)
\]

burada

- \(r=|z|\) modülüdür,
- \(\theta\) pozitif gerçek eksenden saat yönünün tersine ölçülen açıdır,
- açılara genellikle **argüman** denir.

Dik üçgenden:

\[
a=r\cos\theta,\qquad b=r\sin\theta.
\]

\[
r=\sqrt{a^2+b^2},
\qquad
\tan\theta=\frac ba
\]

ancak \(\tan\theta=b/a\) tek başına hangi çeyrekte olunduğunu söylemez. \((a,b)\) noktasının bulunduğu çeyrek kullanılmalıdır.

Örnek: \(z=1+i\).

\[
r=\sqrt{1^2+1^2}=\sqrt2
\]

Birinci çeyrekte olduğundan açı:

\[
\theta=\frac\pi4.
\]

Kutupsal biçim:

\[
1+i=\sqrt2\left(\cos\frac\pi4+i\sin\frac\pi4\right).
\]

Önemli açılar:

\[
1=e^{i0}
\]

\[
i=e^{i\pi/2}
\]

\[
-1=e^{i\pi}
\]

\[
-i=e^{i3\pi/2}=e^{-i\pi/2}
\]

\[
1=e^{i2\pi}
\]

Bir açıyı \(2\pi\) ekleyip çıkarmak aynı yönü verir. Bu yüzden

\[
e^{i\theta}=e^{i(\theta+2k\pi)},\qquad k\in\mathbb Z.
\]

## 13. Euler formülü

Euler formülü:

\[
\boxed{e^{i\theta}=\cos\theta+i\sin\theta}.
\]

Bu bağıntı, üstel fonksiyonun karmaşık üs biçimini dönme ve açı ile bağlar.

Nereden geldiğini seri açılımından görebiliriz:

\[
e^{i\theta}
=1+i\theta+\frac{(i\theta)^2}{2!}
+\frac{(i\theta)^3}{3!}
+\frac{(i\theta)^4}{4!}
+\cdots.
\]

\(i^2=-1,\ i^3=-i,\ i^4=1\) kullanılarak gerçek ve sanal terimler ayrılır:

\[
e^{i\theta}
=
\left(1-\frac{\theta^2}{2!}
+\frac{\theta^4}{4!}-\cdots\right)
+
i\left(\theta-\frac{\theta^3}{3!}
+\frac{\theta^5}{5!}-\cdots\right).
\]

Parantezler sırasıyla \(\cos\theta\) ve \(\sin\theta\)'nın seri açılımlarıdır. Bu yüzden Euler formülü elde edilir.

Temel sonuç:

\[
|e^{i\theta}|
=\sqrt{\cos^2\theta+\sin^2\theta}
=1.
\]

\(e^{i\theta}\) karmaşık düzlemde birim çember üzerinde açı \(\theta\)'ya karşılık gelen noktadır.

## 14. Euler biçimiyle kutupsal gösterim

Kutupsal biçim Euler biçimine geçer:

\[
z=r(\cos\theta+i\sin\theta)=re^{i\theta}.
\]

Örnek:

\[
1+i=\sqrt2e^{i\pi/4}.
\]

Kontrol:

\[
\sqrt2e^{i\pi/4}
=\sqrt2\left(\cos\frac\pi4+i\sin\frac\pi4\right)
=\sqrt2\left(\frac1{\sqrt2}+i\frac1{\sqrt2}\right)
=1+i.
\]

Başka örnek:

\[
3e^{i\pi/2}=3i.
\]

\[
2e^{i\pi}=-2.
\]

\[
5e^{-i\pi/2}=-5i.
\]

## 15. Euler'deki en ünlü özdeşlik

\(\theta=\pi\) koyarsak:

\[
e^{i\pi}=\cos\pi+i\sin\pi=-1+i0=-1.
\]

Her iki tarafa 1 eklenirse:

\[
\boxed{e^{i\pi}+1=0}.
\]

Bu özdeşlik \(\pi,e,i,1,0\) gibi temel sabitleri tek bir denklemde birleştirir.

## 16. Euler biçiminde çarpma

İki karmaşık sayı

\[
z_1=r_1e^{i\theta_1},\qquad
z_2=r_2e^{i\theta_2}
\]

olsun. Çarpımları:

\[
z_1z_2=r_1r_2e^{i(\theta_1+\theta_2)}.
\]

Bu kuralın anlamı:

- büyüklükler çarpılır,
- açılar toplanır.

Örnek:

\[
(2e^{i\pi/3})(3e^{i\pi/6})
=6e^{i(\pi/3+\pi/6)}
=6e^{i\pi/2}
=6i.
\]

Bölmede:

\[
\frac{r_1e^{i\theta_1}}{r_2e^{i\theta_2}}
=\frac{r_1}{r_2}e^{i(\theta_1-\theta_2)}.
\]

Yani bölmek büyüklükleri böler, açıları çıkarır.

## 17. Kuvvetler ve de Moivre bağıntısı

\[
(re^{i\theta})^n=r^ne^{in\theta}.
\]

Örnek:

\[
(1+i)^4
=(\sqrt2e^{i\pi/4})^4
=(\sqrt2)^4e^{i\pi}
=4(-1)
=-4.
\]

Burada açı her kuvvette \(n\) katına çıkar.

Bu bağıntı trigonometrik kuvvetler için de yazılabilir:

\[
(\cos\theta+i\sin\theta)^n
=\cos(n\theta)+i\sin(n\theta).
\]

## 18. Kökler

Bir karmaşık sayının \(n\) tane \(n\)-inci kökü vardır. \(z=re^{i\theta}\) ise kökler:

\[
\sqrt[n]{r}\,
e^{i(\theta+2k\pi)/n},
\qquad k=0,1,\ldots,n-1.
\]

Örnek olarak \(\sqrt{i}\) için \(i=e^{i\pi/2}\) yazılır:

\[
\sqrt{i}
=e^{i(\pi/2+2k\pi)/2}
\]

Burada iki kök vardır:

\[
k=0:\quad e^{i\pi/4}
=\frac1{\sqrt2}+i\frac1{\sqrt2}
\]

\[
k=1:\quad e^{i5\pi/4}
=-\frac1{\sqrt2}-i\frac1{\sqrt2}.
\]

Bunlar birbirinin negatifidir ve ikisi de kareleri alındığında \(i\) verir.

## 19. Modül-kare ve olasılık

Klasik olasılık ile karmaşık genliğin arasındaki farkı ayırt etmek gerekir.

Bir kubitin durumu:

\[
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,
\qquad
\alpha,\beta\in\mathbb C.
\]

\(\alpha\) ve \(\beta\), 0 ve 1 sonuçlarına ait **genlikler**dir.

Ölçüm olasılıkları:

\[
P(0)=|\alpha|^2,
\qquad
P(1)=|\beta|^2.
\]

Bu olasılıkların toplamı 1 olmalıdır:

\[
|\alpha|^2+|\beta|^2=1.
\]

Örnek:

\[
|\psi\rangle=\frac1{\sqrt2}|0\rangle+\frac{i}{\sqrt2}|1\rangle.
\]

Olasılıklar:

\[
P(0)=\left|\frac1{\sqrt2}\right|^2=\frac12,
\]

\[
P(1)=\left|\frac{i}{\sqrt2}\right|^2
=\frac{|i|^2}{2}
=\frac12.
\]

Her ölçümde %50 olasılıkla 0 veya 1 elde edilir.

## 20. Faz nedir?

Kutupsal biçimde

\[
\alpha=re^{i\theta}.
\]

- \(r=|\alpha|\) büyüklüktür.
- \(\theta\) açı veya **fazdır**.

Örnek genlikler:

\[
\alpha=\frac1{\sqrt2},
\qquad
\beta=\frac{i}{\sqrt2}
=\frac1{\sqrt2}e^{i\pi/2}.
\]

Büyüklükler her ikisi için \(1/\sqrt2\), ancak ikinci genliğin fazı \(\pi/2\)'dir.

Bir genliği \(-1=e^{i\pi}\) ile çarpmak modülü değiştirmez:

\[
\left|-\frac1{\sqrt2}\right|^2
=\frac12
=\left|\frac1{\sqrt2}\right|^2.
\]

Bu nedenle tek başına bir genliğin önündeki -1 işareti o sonucun tek başına olasılığını değiştirmez.

## 21. Global faz ve göreli faz

Bir durumun tüm bileşenlerini aynı sayı ile çarpmak **global faz** değişimidir:

\[
|\psi\rangle\rightarrow e^{i\theta}|\psi\rangle.
\]

Örnek:

\[
|\psi\rangle=\frac{|0\rangle+i|1\rangle}{\sqrt2},
\qquad
e^{i\pi}|\psi\rangle=-|\psi\rangle.
\]

Fiziksel olarak ölçülebilen olasılıklar değişmez. Olasılıkların tamamı modül kareyle hesaplanır ve bütün bileşenleri aynı etki etkilemez.

Bileşenler arasındaki fark ise **göreli fazdır**:

\[
\frac{|0\rangle+i|1\rangle}{\sqrt2}
\]

ile

\[
\frac{|0\rangle+|1\rangle}{\sqrt2}
\]

arasındaki fark, ikinci bileşenin göreli fazıdır. Bu fark kuantum işlemi uygulandığında ölçüm olasılıklarını değiştirebilir.

## 22. Girişim

Bir kuantum sonucu, birden fazla yolun veya bileşenin genliğinin toplamıyla hesaplanır:

\[
\text{toplam genlik}=
\text{1. yolun genliği}+
\text{2. yolun genliği}.
\]

Sonra toplamın modül karesi olasılığı verir.

### Yapıcı girişim

İki eşit pozitif genlik:

\[
\frac1{\sqrt2}+\frac1{\sqrt2}=\sqrt2.
\]

Toplamın olasılık katkısı büyür.

### Yıkıcı girişim

İki eşit büyüklükte, ters işaretli genlik:

\[
\frac1{\sqrt2}-\frac1{\sqrt2}=0.
\]

Sonuç olasılığının sıfır olduğu bir yıkıcı girişimdir.

Bu, kuantum hesaplamasındaki temel mekanizmalardan biridir. \(-1\) tek başına olasılık değiştirmediği halde, başka bir genlikle toplandığında toplamı sıfır yapabilir veya büyütebilir.

## 23. Hadamard kapısı örneği

Hadamard kapısı:

\[
H|0\rangle=\frac{|0\rangle+|1\rangle}{\sqrt2},
\qquad
H|1\rangle=\frac{|0\rangle-|1\rangle}{\sqrt2}.
\]

### Örnek 1

\[
|+\rangle=\frac{|0\rangle+|1\rangle}{\sqrt2}.
\]

Hadamard sonucu:

\[
H|+\rangle
=\frac{H|0\rangle+H|1\rangle}{\sqrt2}
=|0\rangle.
\]

0 ve 1 durumlarına gelen katkılar:

\[
P(0):\quad \frac1{\sqrt2}\cdot\frac1{\sqrt2}
+\frac1{\sqrt2}\cdot\frac1{\sqrt2}
=1
\]

\[
P(1):\quad \frac1{\sqrt2}\cdot\frac1{\sqrt2}
-\frac1{\sqrt2}\cdot\frac1{\sqrt2}
=0.
\]

Bu nedenle 0 sonucu kesin, 1 sonucu imkânsız olur.

### Örnek 2

\[
|-\rangle=\frac{|0\rangle-|1\rangle}{\sqrt2}.
\]

Hadamard sonucu:

\[
H|-\rangle=|1\rangle.
\]

Burada iki başlangıç durumu ölçümden önce aynı 0/1 olasılıklarına sahip olabilir, fakat göreli işaret veya faz farklıdır. Ardındaki işlem bu farkı sonuca dönüştürür.

## 24. Neden kuantumda karmaşık sayılar?

Gerçek sayılarla da kısıtlı veya dönüştürülmüş kuantum modelleri kurulabilir. Ancak genel kuantum teorisi için karmaşık sayılar doğal hesap çerçevesidir. Nedenleri:

1. **Açı taşımak:** \(e^{i\theta}\), büyüklüğü ve fazı tek sembolde gösterir.
2. **Dönme yapmak:** Karmaşık çarpma açıya göre döndürür ve büyüklüğü ölçekler.
3. **Girişimi göstermek:** Artı ve eksi işaretleri genliklerin birleşince güçlenmesine veya sıfırlanmasına neden olabilir.
4. **Olasılık üretmek:** Genliğin modül karesi gerçek, negatif olmayan olasılık verir.

Gerçek sayılar, karmaşık sayıların \(\mathbb C=\mathbb R^2\) yapısına gömülmüş özel alt kümesidir. Ancak açının ve döndürmenin doğal yazımı için iki bileşenli karmaşık sayı biçimi gereklidir.

## 25. Çözümlü alıştırmalar

### Alıştırma A

\(z=1+2i\) ve \(w=3-i\) için \(z+w,\ zw,\ \overline z,\ |z|\) bulunuz.

**Çözüm:**

\[
z+w=4+i.
\]

\[
zw=(1+2i)(3-i)
=3-i+6i-2i^2
=5+5i.
\]

\[
\overline z=1-2i.
\]

\[
|z|=\sqrt{1^2+2^2}=\sqrt5.
\]

### Alıştırma B

\((1-i)/(2+i)\) bölmesini hesaplayın.

**Çözüm:**

\[
\frac{(1-i)(2-i)}{(2+i)(2-i)}
=\frac{2-i-2i+i^2}{5}
=\frac{1-3i}{5}
=\frac15-\frac35i.
\]

### Alıştırma C

\(z=2e^{i\pi/3}\) sayısını \(a+bi\) biçimine çevirin.

**Çözüm:**

\[
z=2(\cos\pi/3+i\sin\pi/3)
=2(1/2+i\sqrt3/2)
=1+i\sqrt3.
\]

### Alıştırma D

\(|\psi\rangle=(2|0\rangle+i|1\rangle)/3\) bir geçerli normalize durum mudur?

**Çözüm:**

\[
\alpha=\frac23,\qquad \beta=\frac i3.
\]

\[
|\alpha|^2+|\beta|^2
=\frac49+\frac19
=\frac59\ne1.
\]

Bu yüzden geçerli normalize bir kubit durumu değildir.

### Alıştırma E

\(e^{i\pi/2}+e^{i3\pi/2}\) toplamı nedir?

**Çözüm:**

\[
e^{i\pi/2}=i,\qquad e^{i3\pi/2}=-i.
\]

\[
i+(-i)=0.
\]

Bu da yıkıcı girişimin karmaşık sayı düzlemindeki basit örneğidir.

## 26. Kısa tekrar ve aktif hatırlama

1. Karmaşık sayı \(a+bi\)'nde gerçek ve sanal kısım hangileridir?
2. \(i^2\) neden \(-1\)'dir?
3. Karmaşık sayılarda eşlenik ve modül ne işe yarar?
4. \(z\overline z\) neden \(|z|^2\)'ye eşittir?
5. Kutupsal biçimde modül ve açı neyi ifade eder?
6. Euler formülü neden \(\cos\theta+i\sin\theta\)'dır?
7. Karmaşık sayı çarpmada büyüklükler ve açılar nasıl değişir?
8. Genlik ile olasılık arasındaki fark nedir?
9. Global faz ile göreli faz arasındaki fark nedir?
10. Yıkıcı girişim hangi durumda oluşur?
11. \(|0\rangle\) ve \(|1\rangle\) genliklerinden olasılıklar nasıl bulunur?
12. \(-1\) fazı tek başına olasılığı neden değiştirmez fakat kuantum işleminde etkili olabilir?
