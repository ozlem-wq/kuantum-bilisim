# Vektörler ve lineer bağımsızlık

> **Bu notun hedefi:** Vektörleri ve lineer bağımsızlığı yalnızca formül olarak hatırlamak değil; bir kümenin neyi ifade ettiğini, bağımlılığı nasıl test edeceğini ve bu fikirlerin kuantum bilişimde neden önemli olduğunu anlayabilmek.

## 1. Vektör nedir?

Bir vektörü, belirli bir sırayla yazılmış sayıların oluşturduğu bir nesne olarak düşünebilirsin:

$$
\mathbf{v}=(v_1,v_2,\ldots,v_n).
$$

Burada $n$, vektörün **bileşen sayısıdır**; vektörün ait olduğu uzayın **boyutunu** belirtir. Örneğin $(2,-1,4)$, üç bileşenli bir vektördür ve $\mathbb{R}^3$'te yaşar. Boyut, koordinat sayısıdır; vektörün uzunluğu değildir. Uzunluk kavramı aşağıda ayrıca tanımlanacaktır.

### Cebirsel ve geometrik bakış

- **Cebirsel bakış:** Vektör, toplama ve skalerle çarpma işlemlerine sahip sıralı bir bileşenler listesidir. Hesap yaparken bileşenleri kullanırız.
- **Geometrik bakış:** $\mathbb{R}^2$'de vektör düzlemde, $\mathbb{R}^3$'te uzayda başlangıç noktası orijinde olan bir okla gösterilebilir. Okun yönü ve uzunluğu vektörü görselleştirmeye yardım eder.
- Bu ok resmi sezgi sağlar ama vektörün tanımı yalnızca “uzayda bir ok” değildir. Daha yüksek boyutlarda da vektörler vardır; onları çizmek zorlaşsa da cebirsel kurallar değişmez.

Bir vektör çoğunlukla sütun olarak yazılır:

$$
\mathbf{v}=
\begin{bmatrix}
v_1\\v_2\\\vdots\\v_n
\end{bmatrix}.
$$

Satır ya da sütun yazımı seçimi, özellikle matrislerle çarpımda önem kazanır. Bu notta vektörleri kavramsal olarak sıralı bileşenler, matris işlemlerinde ise sütun vektörleri olarak ele alacağız.

### $\mathbb{R}^n$ ve $\mathbb{C}^n$

- $\mathbb{R}^n$, $n$ bileşeni de **gerçek sayı** olan vektörlerin uzayıdır. Örnek: $(1.5,-2)\in\mathbb{R}^2$.
- $\mathbb{C}^n$, $n$ bileşeni de **karmaşık sayı** olan vektörlerin uzayıdır. Örnek: $(1+i,\,2-i)\in\mathbb{C}^2$.

Genel olarak bileşenlerin seçildiği sayı kümesini (alanı) $\mathbb{F}$ ile göstereceğiz; bu notta çoğunlukla $\mathbb{F}=\mathbb{R}$ veya $\mathbb{F}=\mathbb{C}$ olacaktır. Bir vektörün bileşen sayısını ve hangi alanda çalıştığımızı bilmek gerekir: aynı bileşenler farklı alanlarda farklı lineer bağımsızlık sonuçları verebilir.

### Vektör eşitliği

İki vektör eşitse bileşen sayıları aynı olmalı ve karşılıklı her bileşen eşit olmalıdır:

$$
(a_1,\ldots,a_n)=(b_1,\ldots,b_n)
\quad\Longleftrightarrow\quad
a_j=b_j\ \text{her }j\text{ için}.
$$

Örneğin $(1,2,3)\ne(1,2)$; bileşen sayıları farklıdır. $(1,2,3)=(1,2,4)$ de yanlıştır; üçüncü bileşenler farklıdır.

## 2. Vektör işlemleri

Aynı boyutlu iki vektörün toplamı, karşılıklı bileşenleri toplayarak bulunur:

$$
(a_1,\ldots,a_n)+(b_1,\ldots,b_n)
=(a_1+b_1,\ldots,a_n+b_n).
$$

Bir vektörü skalerle (tek bir sayı ile) çarparken her bileşen o sayıyla çarpılır:

$$
c(a_1,\ldots,a_n)=(ca_1,\ldots,ca_n).
$$

Örneğin $\mathbf{u}=(1,-2)$ ve $\mathbf{v}=(3,4)$ ise

$$
\mathbf{u}+\mathbf{v}=(4,2),\qquad
2\mathbf{u}=(2,-4),\qquad
\mathbf{v}-\mathbf{u}=(2,6).
$$

**Sıfır vektörü**, bütün bileşenleri sıfır olan vektördür:

$$
\mathbf{0}=(0,\ldots,0).
$$

Her boyutta toplamada etkisiz elemandır: $\mathbf{v}+\mathbf{0}=\mathbf{v}$. $\mathbf{v}$'nin **toplamsal tersi** $-\mathbf{v}=(-v_1,\ldots,-v_n)$ olup $\mathbf{v}+(-\mathbf{v})=\mathbf{0}$ eşitliğini sağlar.

## 3. Norm: vektörün uzunluğu

Gerçek bileşenli bir vektörün Öklid normu (uzunluğu)

$$
\|\mathbf{v}\|_2=\sqrt{v_1^2+\cdots+v_n^2}
$$

olarak tanımlanır. Örneğin $\mathbf{v}=(3,4)$ için $\|\mathbf{v}\|_2=5$. Üç boyutta bu, Pisagor teoreminin üç bileşene uygulanmasıdır; daha yüksek boyutlarda aynı cebirsel tanım kullanılır.

Karmaşık bileşenlerde kare yerine **mutlak değer karesi** kullanılır:

$$
\|\mathbf{v}\|_2=
\sqrt{|v_1|^2+\cdots+|v_n|^2},
\qquad \mathbf{v}\in\mathbb{C}^n.
$$

Örneğin $\mathbf{z}=(1,i)$ ise $\|\mathbf{z}\|_2=\sqrt{|1|^2+|i|^2}=\sqrt{2}$. Burada $i^2=-1$ diye bileşenlerin karelerini doğrudan toplayıp karekök almak yanlış ve hatta negatif bir sayı verebilir; uzunluk negatif olamayacağı için mutlak değer kullanırız.

Sıfır olmayan $\mathbf{v}$ için $\mathbf{v}/\|\mathbf{v}\|_2$ normu 1 olan aynı yönlü vektördür; buna **birim vektör** denir. Her normu 1 olan vektör birim vektördür, fakat her vektör birim değildir.

## 4. Lineer kombinasyon ve germe (span)

Vektörler $\mathbf{v}_1,\ldots,\mathbf{v}_k$ ve skalerler $c_1,\ldots,c_k\in\mathbb{F}$ olsun. Şu biçimdeki vektöre bunların **lineer kombinasyonu** denir:

$$
c_1\mathbf{v}_1+\cdots+c_k\mathbf{v}_k.
$$

Katsayılar sıfır olabilir; önemli olan her katsayının seçilen alandan gelmesidir. Bütün olası lineer kombinasyonların kümesine bu vektörlerin **gerdiği uzay** veya **span** denir:

$$
\operatorname{span}\{\mathbf{v}_1,\ldots,\mathbf{v}_k\}
=\left\{\sum_{j=1}^{k}c_j\mathbf{v}_j:\ c_j\in\mathbb{F}\right\}.
$$

Sezgisel olarak span, elindeki vektörleri skalerle büyütüp/küçültüp topladığında ulaşabileceğin bütün vektörlerdir.

- $\operatorname{span}\{(1,0)\}$, düzlemde yalnızca $x$ eksenidir: $(a,0)$ biçimindeki bütün vektörler.
- $\operatorname{span}\{(1,0),(0,1)\}=\mathbb{R}^2$; çünkü her $(x,y)=x(1,0)+y(0,1)$ yazılabilir.
- $\operatorname{span}\{\mathbf{0}\}=\{\mathbf{0}\}$.

**Lineer kombinasyonu afin kombinasyonla karıştırma.** Lineer kombinasyonda katsayıların toplamının 1 olması gerekmez. Afin kombinasyonda ayrıca $\sum_j c_j=1$ koşulu bulunur. Örneğin $2\mathbf{u}+3\mathbf{v}$ bir lineer kombinasyondur; katsayıların toplamı 5 olsa da sorun yoktur. İki kavramın geometrik anlamları farklıdır.

## 5. Lineer bağımsızlık

$\mathbf{v}_1,\ldots,\mathbf{v}_k\in\mathbb{F}^n$ vektörleri, **seçilen alan $\mathbb{F}$ üzerinde lineer bağımsızdır** ancak ve ancak

$$
c_1\mathbf{v}_1+\cdots+c_k\mathbf{v}_k=\mathbf{0}
\quad\Longrightarrow\quad
c_1=\cdots=c_k=0
$$

oluyorsa. Yani sıfır vektörünü üreten tek lineer kombinasyon **trivial kombinasyon** denen, bütün katsayıların sıfır olduğu kombinasyondur.

Eğer sıfır olmayan katsayılara sahip en az bir çözüm varsa vektörler **lineer bağımlıdır**. Bu tanımın kullanışlı eşdeğer yorumu şudur:

> Bir küme lineer bağımlıdır ancak ve ancak içindeki vektörlerden en az biri, diğerlerinin lineer kombinasyonu olarak yazılabilir.

Neden? Bağımlılık eşitliğinde sıfır olmayan bir katsayıyı karşı tarafa geçirip o vektöre bölebiliriz. Tersine, bir vektör diğerlerinin kombinasyonuysa terimleri aynı tarafa taşıyarak sıfır olmayan katsayılı bir sıfır kombinasyonu elde ederiz.

### Bağımlılığın hemen görülen durumları

- **Sıfır vektörü varsa:** Küme bağımlıdır. Çünkü o vektörün katsayısını 1, diğer katsayıları 0 seçmek sıfırı verir ve katsayılar tümüyle sıfır değildir.
- **Aynı vektör iki kez varsa:** Küme bağımlıdır. Örneğin $\mathbf{v}-\mathbf{v}=\mathbf{0}$.
- **Bir vektör diğerinin skaler katıysa:** İkisi (sıfır olmayan tek vektör durumunda) bağımlıdır. Örneğin $(2,4)=2(1,2)$.
- Bunlar bağımlılığı göstermenin kolay yollarıdır; bu örüntüler görünmüyorsa küme mutlaka bağımsız demek değildir. Bağımlılık daha karmaşık kombinasyonlarla da ortaya çıkabilir.

## 6. Geometrik sezgi ve sınırları

### $\mathbb{R}^2$'de

- Tek bir sıfır olmayan vektör bağımsızdır.
- İki vektör, aynı doğru üzerinde değilse bağımsızdır; biri diğerinin skaler katıysa bağımlıdır.
- İki bağımsız vektör düzlemin tamamını gerer.
- Düzlemde üç veya daha fazla vektör her zaman bağımlıdır.

### $\mathbb{R}^3$'te

- Tek bir sıfır olmayan vektör bağımsızdır.
- İki vektör, biri diğerinin katı değilse bağımsızdır; germe uzayları orijinden geçen bir düzlemdir.
- Üç vektör, orijinden geçen aynı düzlemde değillerse bağımsızdır ve $\mathbb{R}^3$'ü gerer.
- Dört veya daha fazla vektör her zaman bağımlıdır.

Bu çizilebilir sezgiler “aynı doğru/düzlemde olma” üzerinden çalışır. $\mathbb{R}^4$ ve ötesinde de tanım ve cebir aynıdır; yalnızca görselleştirme kolaylığı kaybolur. Bu nedenle genel durumda cebirsel testleri kullanırız.

## 7. Denklem sistemi, sütunlar ve pivot testi

Vektörleri bir matrisin sütunlarına yerleştirelim:

$$
A=
\begin{bmatrix}
|&|&&|\\
\mathbf{v}_1&\mathbf{v}_2&\cdots&\mathbf{v}_k\\
|&|&&|
\end{bmatrix}.
$$

O zaman

$$
c_1\mathbf{v}_1+\cdots+c_k\mathbf{v}_k=\mathbf{0}
\quad\Longleftrightarrow\quad
A\mathbf{c}=\mathbf{0},\qquad
\mathbf{c}=
\begin{bmatrix}c_1\\ \vdots\\c_k\end{bmatrix}.
$$

Dolayısıyla sütun vektörleri bağımsızdır ancak ve ancak homojen sistem $A\mathbf{c}=\mathbf{0}$'ın **yalnızca trivial çözümü** varsa. Gauss eliminasyonuyla $A$'yı satır basamak biçimine getir:

1. Her sütundaki lider (pivot) konumu belirle.
2. **Her sütunda pivot varsa** sütunlar lineer bağımsızdır.
3. Pivot olmayan bir sütun varsa serbest değişken vardır; trivial olmayan bir çözüm elde edilir ve sütunlar bağımlıdır.

Bu ölçüte göre sütunların bağımsız olması, matrisin her sütununda pivot bulunması demektir. Satır işlemleri denklemlerin çözüm kümesini korur; dolayısıyla homojen sistemde yalnız trivial çözüm olup olmadığını değiştirmez. Sütunlara pivot kontrolü yapmamız, $k$ katsayısının hepsini sıfıra zorlayıp zorlayamadığımızı belirler.

### Boyutla ilgili iki temel sonuç

1. $\mathbb{F}^n$ içinde **$n$'den fazla vektör her zaman bağımlıdır**. En fazla $n$ pivot sütunu olabilir.
2. **Vektör sayısının $n$ veya daha az olması tek başına bağımsızlık garantisi vermez.** Örneğin $\mathbb{R}^3$'te iki vektör boyuttan az sayıda olsa da $(1,0,0)$ ve $(2,0,0)$ bağımlıdır.

## 8. Determinant testi: ne zaman geçerli?

$n$ tane vektörü $n$ bileşenli sütunlar olarak bir $n\times n$ matrise yerleştirdiğimizde:

$$
\det(A)\ne 0
\quad\Longleftrightarrow\quad
A\text{'nın sütunları bağımsızdır}.
$$

Bu, kare matris için kullanışlı bir testtir. $\det(A)=0$ ise sütunlar bağımlıdır; determinant sıfır değilse bağımsızdır. **Kapsamı sınırlıdır:** Matris kare değilse bu test doğrudan uygulanmaz; kare olmayan matrislerde Gauss eliminasyonu/pivot testi veya rank kullanılabilir. Ayrıca determinant, “her durumda bağımsızlığın tanımı” değil, kare durumda tanımın hesaplanabilir bir sonucudur.

## 9. Çözümlü örnekler

### Örnek 1 — Düzlemde bağımsız iki vektör

$\mathbf{v}_1=(1,2)$ ve $\mathbf{v}_2=(3,1)$, $\mathbb{R}$ üzerinde bağımsız mı?

Sıfır kombinasyonunu kuralım:

$$
c_1(1,2)+c_2(3,1)=(0,0).
$$

Bileşenler

$$
\begin{cases}
c_1+3c_2=0,\\
2c_1+c_2=0
\end{cases}
$$

denklemlerini verir. İlk denklemden $c_1=-3c_2$. İkinciye koyarsak $-6c_2+c_2=-5c_2=0$, dolayısıyla $c_2=0$ ve $c_1=0$. Tek çözüm trivial olduğundan vektörler bağımsızdır. Geometrik kontrol olarak sütun determinantı $1\cdot1-3\cdot2=-5\ne0$.

### Örnek 2 — Bir vektör diğerinin katı

$\mathbf{v}_1=(1,2)$ ve $\mathbf{v}_2=(2,4)$ olsun. $\mathbf{v}_2=2\mathbf{v}_1$ olduğundan

$$
(-2)\mathbf{v}_1+1\mathbf{v}_2=\mathbf{0}
$$

elde edilir. Katsayılar ikisi birden sıfır değildir; vektörler bağımlıdır. Bu eşitlik aynı zamanda $\mathbf{v}_2$'nin diğer vektörün lineer kombinasyonu olduğunu açıkça gösterir.

### Örnek 3 — $\mathbb{R}^3$'te Gauss eliminasyonu

$$
\mathbf{v}_1=(1,0,1),\quad
\mathbf{v}_2=(2,1,3),\quad
\mathbf{v}_3=(0,1,1)
$$

vektörlerinin bağımsızlığını inceleyelim. Bunları sütun yapalım:

$$
A=
\begin{bmatrix}
1&2&0\\
0&1&1\\
1&3&1
\end{bmatrix}
\xrightarrow{R_3\leftarrow R_3-R_1}
\begin{bmatrix}
1&2&0\\
0&1&1\\
0&1&1
\end{bmatrix}
\xrightarrow{R_3\leftarrow R_3-R_2}
\begin{bmatrix}
1&2&0\\
0&1&1\\
0&0&0
\end{bmatrix}.
$$

Üçüncü sütunda pivot yoktur; sistemde serbest değişken vardır. Son satır basamak sistemi

$$
c_1+2c_2=0,\qquad c_2+c_3=0
$$

verir. $c_3=1$ seçersek $c_2=-1$, $c_1=2$ olur; yani

$$
2\mathbf{v}_1-\mathbf{v}_2+\mathbf{v}_3=\mathbf{0}.
$$

Bu, bağımlılığı gösteren sıfır olmayan katsayılı açık bir ilişkidir. Ayrıca $\mathbf{v}_2=2\mathbf{v}_1+\mathbf{v}_3$.

### Örnek 4 — Sayı sınırı yeter koşul değildir

$\mathbb{R}^3$'te yalnızca iki vektör seçmek, bağımsızlık için yeterli değildir. Örneğin

$$
\mathbf{u}=(1,-1,2),\qquad
\mathbf{w}=(-3,3,-6)=-3\mathbf{u}.
$$

$3\mathbf{u}+\mathbf{w}=\mathbf{0}$ bağıntısında katsayılar trivial değildir; dolayısıyla bu iki vektör bağımlıdır. “Üç boyutta iki vektör her zaman bağımsızdır” değil, “bağımsız **olabilir** ama özel olarak kontrol edilmelidir” demeliyiz.

### Örnek 5 — Alanı belirtmek neden önemli?

Şu iki vektörü $\mathbb{C}$ üzerinde ele alalım:

$$
\mathbf{v}_1=(1,i),\qquad \mathbf{v}_2=(i,-1).
$$

$\mathbf{v}_2=i\mathbf{v}_1$ olduğundan $\mathbb{C}$ üzerinde bağımlıdır. Fakat katsayıları $\mathbb{R}$ ile sınırlarsak bağımlılık için $a(1,i)+b(i,-1)=(0,0)$, $a,b\in\mathbb{R}$, olmalıdır. İlk bileşenin gerçek ve sanal kısımları $a=0$ ve $b=0$ verir. Dolayısıyla aynı iki vektör, gerçek vektör uzayı olarak bakıldığında (gerçek skalerlerle) bağımsızdır. Sonuçta kullanılan alanı yazmak önemlidir.

## 10. Kuantum bilişim bağlantısı

Tek kubitin saf durumu, standart hesaplama bazında

$$
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle
=
\begin{bmatrix}\alpha\\\beta\end{bmatrix}
\in\mathbb{C}^2
$$

biçiminde yazılır; burada $\alpha,\beta\in\mathbb{C}$ **olasılık genlikleri**dir. Fiziksel saf durum için normalizasyon koşulu

$$
\langle\psi|\psi\rangle=|\alpha|^2+|\beta|^2=1
$$

olmalıdır. Ölçümde $|0\rangle$ ve $|1\rangle$ sonuçlarının olasılıkları sırasıyla $|\alpha|^2$ ve $|\beta|^2$'dir.

Kets $|0\rangle=\begin{bmatrix}1\\0\end{bmatrix}$ ve $|1\rangle=\begin{bmatrix}0\\1\end{bmatrix}$, $\mathbb{C}^2$'nin standart bazıdır. Bunlar lineer bağımsızdır: $a|0\rangle+b|1\rangle=0$ ise bileşen eşitliğinden $a=b=0$ çıkar. Her bir kubit durumu bu iki vektörün bir lineer kombinasyonudur.

Bir global fazla çarpma, $|\psi\rangle$ ile $e^{i\theta}|\psi\rangle$'yi fiziksel olarak ayırt edilemez yapar; bu yüzden durum vektörünün fiziksel anlamı yalnız tek bir vektör değil, global faza kadar eşdeğer vektörler sınıfıdır. Buna rağmen hesaplamalarda normalize durum vektörünü kullanırız; göreli fazlar ise girişim gibi ölçülebilir sonuçları etkileyebilir.

$n$ kubitin hesaplama bazında $2^n$ baz vektörü vardır; durum uzayı $\mathbb{C}^{2^n}$'dir. Örneğin iki kubitte baz

$$
|00\rangle,\ |01\rangle,\ |10\rangle,\ |11\rangle
$$

olup bir durum dört karmaşık genliğin lineer kombinasyonudur. Dolayısıyla boyut $2^n$'e çıkar; kubit sayısı arttıkça durum vektörünün bileşen sayısı üstel büyür. Bu, lineer cebirin kuantum algoritmaları ve simülasyonları için temel dil olmasının nedenlerinden biridir.

## 11. Sık görülen kavram yanılgıları

1. **“Vektörün boyutu onun uzunluğudur.”** Hayır. Boyut bileşen sayısıdır; norm ise uzunluğu ölçer.
2. **“Vektör sayısı boyuttan küçükse bağımsızdır.”** Hayır. Örneğin aynı doğru üzerindeki iki vektör bağımlı olabilir.
3. **“Sıfır vektörünü üretebiliyorsam bağımlıdır.”** Daha kesin söyleyiş: Trivial olmayan katsayılarla sıfır üretilebiliyorsa bağımlıdır. Bütün katsayıların sıfır olduğu trivial çözüm her zaman vardır.
4. **“Bağımsızlık geometrik resimde hemen görülür.”** İki ve üç boyutta bazı durumlar görünür; genel boyutta denklem/pivot testi güvenilirdir.
5. **“Determinant testi her matrise uygulanır.”** Bu test yalnızca kare matriste, sütunların sayısı satırların sayısına eşitken bu biçimde kullanılabilir.
6. **“Lineer kombinasyonda katsayılar toplamı 1 olmalı.”** Hayır. Bu, afin kombinasyonun ek koşuludur.
7. **“Karmaşık normda bileşenlerin kareleri yeterlidir.”** Hayır. Normda $\sum_j|v_j|^2$ kullanılır.
8. **“Lineer bağımsızlık alandan bağımsızdır.”** Hayır. Skalerlerin $\mathbb{R}$ ya da $\mathbb{C}$ olması sonucu değiştirebilir.

## 12. Çözümlü alıştırmalar

### Alıştırma A

$\mathbf{v}_1=(1,0,1)$, $\mathbf{v}_2=(0,1,1)$ ve $\mathbf{v}_3=(1,1,2)$ vektörleri $\mathbb{R}$ üzerinde bağımsız mı?

**Çözüm:** $\mathbf{v}_3=\mathbf{v}_1+\mathbf{v}_2$. Dolayısıyla

$$
\mathbf{v}_1+\mathbf{v}_2-\mathbf{v}_3=\mathbf{0}
$$

trivial olmayan bir bağıntıdır; vektörler bağımlıdır.

### Alıştırma B

$\mathbf{e}_1=(1,0,0)$ ve $\mathbf{e}_2=(0,1,0)$ vektörlerinin span'i nedir?

**Çözüm:** Her lineer kombinasyon

$$
a\mathbf{e}_1+b\mathbf{e}_2=(a,b,0)
$$

biçimindedir. Dolayısıyla span, $\mathbb{R}^3$'te orijinden geçen $xy$ düzlemidir; tüm $\mathbb{R}^3$ değildir.

### Alıştırma C

$\mathbf{z}=(1+i,\,2i)\in\mathbb{C}^2$ için $\|\mathbf{z}\|_2$ nedir?

**Çözüm:**

$$
\|\mathbf{z}\|_2
=\sqrt{|1+i|^2+|2i|^2}
=\sqrt{2+4}
=\sqrt{6}.
$$

Mutlak değer karesi kullanmak, karmaşık sayıların normunu gerçek ve negatif olmayan bir sayı yapar.

## 13. Kısa tekrar: notu kapat ve hatırla

1. Lineer bağımsızlığın tanımındaki denklem nedir? Bağımlılıkta hangi koşul değişir?
2. Sıfır vektörü içeren bir küme neden bağımlıdır?
3. Üç vektörü bir matrisin sütunları yaptığında bağımsızlığı Gauss eliminasyonuyla nasıl anlarsın?
4. $\mathbb{R}^n$'de $n$'den fazla vektör hakkında ne söyleyebilirsin? $n$ veya daha az vektör için neden aynı sonucu çıkaramazsın?
5. Determinant testinin uygulanabilmesi için matrisin biçimi nasıl olmalıdır?
6. Lineer kombinasyon ile afin kombinasyonun katsayılarına getirilen koşul farkı nedir?
7. Kuantum durumunda genlikler hangi alandandır, norm koşulu nedir ve $n$ kubit uzayının boyutu kaçtır?

**Kendini kontrol et:** Cevaplarında “sıfırdan farklı katsayılarla sıfır vektörü elde etmek”, “her sütunda pivot” ve “kare matris için determinant” fikirlerini kullanabiliyorsan, temel çerçeveyi kurmuşsun demektir.
