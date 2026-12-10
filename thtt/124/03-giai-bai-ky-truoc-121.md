---
layout: thtt_article
title: "Giải các bài toán số 121 (Bài 1/121 – Bài 10/121)"
slug: "03-giai-bai-ky-truoc-121"
section: "Giải bài kỳ trước"
issue: 124
month: "3–4"
year: 1982
magazine_pages: "4–10"
lang: vi
permalink: /thtt/124/03-giai-bai-ky-truoc-121/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 124, tr. 4)</figcaption>
</figure>

## Bài 1/121

**Đề bài.** Hai người cùng viết một số có $k$ chữ số mà chỉ dùng các chữ số $1, 2, 3, 4, 5, 6$. Mỗi người lần lượt viết $1$ chữ số từ trái sang phải.

Hỏi người viết chữ số cuối cùng có thể đảm bảo cho số được viết chia hết cho $9$ không nếu:

a) $k = 1930$,  
b) $k = 1890$,  
c) $k = 1945$.

*Lời giải (của Nguyễn Thanh Dương, lớp 11/1 trường Phan Châu Trinh, Đà Nẵng):*

Đặt $A = \overline{a_1 a_2 \dots a_k}$, như vậy để $A \mathrel{\vdots} 9$ thì cần có $(a_1 + a_2 + \dots + a_k) \mathrel{\vdots} 9$.

a) $k = 1930$: Ta sẽ chứng minh người viết chữ số cuối cùng không thể bảo đảm cho $A \mathrel{\vdots} 9$.

Thật vậy: nếu người I viết số thứ nhất $a_1 = 2$. Người II (người viết chữ số cuối cùng) viết số $a_2$ nào đấy thì người thứ I viết $a_3$ sao cho $a_2 + a_3 = 7$. Tiếp tục, hễ người thứ II viết $a_i$ thì người I lại viết $a_{i+1}$ sao cho $a_i + a_{i+1} = 7$ ($i = 4, 6, 8, \dots, 1928$).

Như vậy

$$\sum_{i=1}^{1930} a_i = 2 + 964 \times 7 + a_{1930} = 6750 + a_{1930}.$$

Mà $6750 \mathrel{\vdots} 9$, còn $a_{1930}$ là một trong các chữ số $1, 2, 3, 4, 5, 6$ nên người II không thể chọn $a_{1930}$ như thế nào để $A \mathrel{\vdots} 9$.

b) $k = 1890$: Người II là người viết chữ số cuối cùng. Nếu người I viết $a_i$, người II viết $a_{i+1}$ sao cho

$$a_i + a_{i+1} = 7 \qquad (i = 1, 3, 5, \dots, 1889).$$

Khi đó

$$\sum_{i=1}^{1890} a_i = 945 \times 7 = 6615 \mathrel{\vdots} 9.$$

Vậy người II (người viết chữ số cuối cùng) luôn đảm bảo được cho $A \mathrel{\vdots} 9$.

c) $k = 1945$: Người I là người viết chữ số cuối cùng. Tương tự như trường hợp b), nếu người I viết $a_i$ thì người II viết $a_{i+1}$ sao cho $a_i + a_{i+1} = 7$ ($i = 1, 3, 5, \dots, 1943$). Khi đó

$$\sum_{i=1}^{1945} a_i = \sum_{i=1}^{1944} a_i + a_{1945} = 972 \times 7 + a_{1945}$$

mà $972 \times 7 = 6804 \mathrel{\vdots} 9$ *(bản in ghi nhầm $927 \times 7 = 6489 \mathrel{\vdots} 9$)*, nên với các chữ số $1, 2, 3, 4, 5, 6$ người I không thể viết $a_{1945}$ để cho $A \mathrel{\vdots} 9$ được.

## Bài 2/121

**Đề bài.** Nếu viết số $1980$ thành tổng các số chính phương thì cần phải có ít nhất bao nhiêu số hạng?

*Lời giải.*

— Giả sử ta có $1980 = a^2 + b^2$ ($a, b \in \mathbb{N}$). Do $1980 \mathrel{\vdots} 4$ và

$$(2k + 1)^2 \equiv 1 \pmod 4, \qquad (2k)^2 \equiv 0 \pmod 4, \tag{1}$$

nên ta thấy $a$ và $b$ đều phải chẵn.

Đặt $a = 2a_1$ và $b = 2b_1$, ta có $1980 = 4a_1^2 + 4b_1^2$ hay

$$495 = a_1^2 + b_1^2 \qquad (a_1, b_1 \in \mathbb{N}).$$

Do vế trái của đẳng thức lẻ nên trong $a_1$ và $b_1$ phải có một số lẻ, nhưng như vậy thì rõ ràng $a_1^2 + b_1^2 \equiv 1 \pmod 4$ còn $495 \equiv 3 \pmod 4$, do vậy không thể có đẳng thức $495 = a_1^2 + b_1^2$, tức là $1980 \ne a^2 + b^2$.

— Giả sử ta có $1980 = a^2 + b^2 + c^2$ ($a, b, c \in \mathbb{N}$).

Theo nhận xét trên suy ra từ $a^2 + b^2 + c^2 = 1980 \mathrel{\vdots} 4$ thì phải có $a, b, c$ đều chẵn.

Đặt $a = 2a_1$, $b = 2b_1$, $c = 2c_1$. Ta có

$$1980 = 4a_1^2 + 4b_1^2 + 4c_1^2 \quad \text{hay} \quad 495 = a_1^2 + b_1^2 + c_1^2 \quad (a_1, b_1, c_1 \in \mathbb{N}).$$

Vì $a_1^2 + b_1^2 + c_1^2 = 495 \equiv 3 \pmod 4$ nên suy ra $a_1, b_1, c_1$ đều lẻ.

Đặt $a_1 = 2a_2 + 1$, $b_1 = 2b_2 + 1$, $c_1 = 2c_2 + 1$ ($a_2, b_2, c_2 \in \mathbb{N}$). Ta có

$$495 = 4a_2^2 + 4a_2 + 1 + 4b_2^2 + 4b_2 + 1 + 4c_2^2 + 4c_2 + 1$$

hay

$$123 = a_2^2 + a_2 + b_2^2 + b_2 + c_2^2 + c_2 = a_2(a_2 + 1) + b_2(b_2 + 1) + c_2(c_2 + 1).$$

Ta thấy các số $a_2(a_2 + 1)$, $b_2(b_2 + 1)$ và $c_2(c_2 + 1)$ đều chẵn mà $123$ lại là số lẻ. Vậy vô lý. Do đó $1980 \ne a^2 + b^2 + c^2$ với $a, b, c \in \mathbb{N}$.

Mặt khác ta thấy $1980 = 4^2 + 14^2 + 18^2 + 38^2$.

Vậy muốn biểu diễn số $1980$ thành tổng của các số chính phương thì cần ít nhất là $4$ số hạng.

## Bài 3/121

**Đề bài.** Chứng minh rằng với mọi số tự nhiên $n$ thì hiệu $(2n)^{2n} - 1$ không thể là lũy thừa của một số tự nhiên với số mũ nguyên dương và lớn hơn $1$.

*Lời giải.* Ta chứng minh bằng phản chứng.

Giả sử có một số tự nhiên $a$ và một số nguyên dương $k \ge 2$ sao cho

$$(2n)^{2n} - 1 = a^k \quad \text{hay} \quad \bigl[(2n)^n + 1\bigr]\bigl[(2n)^n - 1\bigr] = a^k. \tag{1}$$

Vì $(2n)^n + 1$ và $(2n)^n - 1$ là hai số lẻ liên tiếp, do đó chúng nguyên tố cùng nhau. Nhưng tích của chúng là lũy thừa bậc $k$ của một số tự nhiên. Do đó mỗi số $(2n)^n + 1$ và $(2n)^n - 1$ cũng là lũy thừa bậc $k$ của một số tự nhiên. Tức là

$$(2n)^n + 1 = b^k, \qquad (2n)^n - 1 = c^k, \qquad b > c \ge 1.$$

Do đó $b^k - c^k = \bigl[(2n)^n + 1\bigr] - \bigl[(2n)^n - 1\bigr] = 2$.

Vì $k \ge 2$, $b > c \ge 1$, nên đẳng thức $b^k - c^k = 2$ không thể xảy ra.

Vậy không có số $a$ nào thỏa mãn đẳng thức $(1)$.

*L.T.H.*

## Bài 4/121

**Đề bài.** Giải hệ phương trình:

$$\begin{cases}
\dfrac{x^2 - yz}{a} = \dfrac{y^2 - zx}{b} = \dfrac{z^2 - xy}{c} & (a, b, c \ne 0), \\[8pt]
x + y + z = a + b + c.
\end{cases}$$

*Lời giải.*

Đặt $1/t$ là giá trị chung của ba tỉ số trong phương trình đầu (chú ý rằng $t \ne 0$ vì theo giả thiết $a, b, c$ đều $\ne 0$), rồi tính $a, b, c$ theo $t$ và $x, y, z$. Ta được (trong trường hợp $t \ne \infty$ hay $1/t \ne 0$):

$$a = t(x^2 - yz), \qquad b = t(y^2 - zx), \qquad c = t(z^2 - xy).$$

Từ đó suy ra:

$$a^2 - bc = t^2 x (x^3 + y^3 + z^3 - 3xyz)$$

và hai hệ thức nữa tương tự (đối với $b^2 - ca$ và $c^2 - ab$).

Đối chiếu ba đẳng thức đó, ta được:

$$\frac{a^2 - bc}{x} = \frac{b^2 - ca}{y} = \frac{c^2 - ab}{z}.$$

Đặt giá trị chung của ba tỉ số này bằng $1/\lambda$ rồi thay vào phương trình cuối cùng của hệ, ta đi tới biểu thức nghiệm của hệ đã cho như sau ($\lambda \ne 0$):

1)

$$\begin{cases}
x = \lambda(a^2 - bc), \\
y = \lambda(b^2 - ca), \\
z = \lambda(c^2 - ab),
\end{cases}$$

trong đó:

$$\lambda = \frac{2(a + b + c)}{(b - c)^2 + (c - a)^2 + (a - b)^2}.$$

(Nếu $\lambda = 0$ thì $x = y = z = 0$ cũng thỏa mãn các biểu thức nghiệm ứng với trường hợp $\lambda \ne 0$.)

2) Trường hợp $t = \infty$ hay $1/t = 0$, ta được:

$$x = y = z = \frac{a + b + c}{3}.$$

*N.Đ.P.*

## Bài 5/121

**Đề bài.** Giả sử $O$ là tâm đường tròn nội tiếp và $H$ là trực tâm của tam giác $ABC$. Chứng minh:

1) $\dfrac{OA^2}{AB \cdot AC} + \dfrac{OB^2}{BC \cdot BA} + \dfrac{OC^2}{CA \cdot CB} = 1$;

2) $\dfrac{HB \cdot HC}{AB \cdot AC} + \dfrac{HC \cdot HA}{BC \cdot BA} + \dfrac{HA \cdot HB}{CA \cdot CB} = 1$ nếu $A, B, C \le 90^\circ$. Kết quả thế nào nếu $A > 90^\circ$?

*Lời giải.*

1) Gọi $M, N, P$ lần lượt là tiếp điểm của đường tròn nội tiếp tam giác $ABC$ với các cạnh $AB, BC, CA$. Ta có:

$$\begin{aligned}
M &= \frac{OA^2}{AB \cdot AC} + \frac{OB^2}{BC \cdot BA} + \frac{OC^2}{CA \cdot CB} \\
  &= \frac{OA^2 \sin A}{2\,\mathrm{dt}(ABC)} + \frac{OB^2 \sin B}{2\,\mathrm{dt}(ABC)} + \frac{OC^2 \sin C}{2\,\mathrm{dt}(ABC)}.
\end{aligned}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-03-bai5-h1.svg' | relative_url }}" alt="Hình 1 (Bài 5/121): Tam giác ABC với tâm đường tròn nội tiếp O và các tiếp điểm M, N, P">
  <figcaption>Hình 1</figcaption>
</figure>

Nhưng:

$$OA^2 \sin A = 2\, OA \sin\frac{A}{2} \cdot OA \cos\frac{A}{2} = 2\, OP \cdot AP = 2\,\mathrm{dt}(AMOP).$$

Tương tự ta có:

$$OB^2 \sin B = 2\,\mathrm{dt}(BNOM), \qquad OC^2 \sin C = 2\,\mathrm{dt}(CPON).$$

Vậy:

$$M = \frac{2\,\mathrm{dt}(AMOP) + 2\,\mathrm{dt}(BNOM) + 2\,\mathrm{dt}(CPON)}{2\,\mathrm{dt}(ABC)} = \frac{2\,\mathrm{dt}(ABC)}{2\,\mathrm{dt}(ABC)} = 1 \qquad (\text{đpcm}).$$

2) Chứng minh dễ dàng với trường hợp một góc của tam giác $ABC$ bằng $90^\circ$.

Giả sử tam giác $ABC$ có các góc đều nhọn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-03-bai5-h2.svg' | relative_url }}" alt="Hình 2 (Bài 5/121): Tam giác nhọn ABC và trực tâm H">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có:

$$\frac{HB \cdot HC}{AB \cdot AC} = \frac{HB \cdot HC \sin A}{AB \cdot AC \sin A} = \frac{HB \cdot HC \sin \widehat{BHC}}{AB \cdot AC \sin A} = \frac{2\,\mathrm{dt}(HBC)}{2\,\mathrm{dt}(ABC)}.$$

Tương tự ta có:

$$\frac{HC \cdot HA}{BC \cdot BA} = \frac{2\,\mathrm{dt}(HCA)}{2\,\mathrm{dt}(ABC)}, \qquad \frac{HA \cdot HB}{CA \cdot CB} = \frac{2\,\mathrm{dt}(HAB)}{2\,\mathrm{dt}(ABC)}.$$

Từ đó suy ra điều phải chứng minh.

Khi $A > 90^\circ$ thì đẳng thức trên không đúng vì khi đó $\dfrac{HB \cdot HC}{AB \cdot AC} > 1$ và do đó cả vế trái lớn hơn vế phải.

(Các bạn cũng dễ chứng minh được rằng trong trường hợp $A > 90^\circ$ thì ta có:

$$\frac{HB \cdot HC}{AB \cdot AC} - \frac{HC \cdot HA}{BC \cdot BA} - \frac{HA \cdot HB}{CA \cdot CB} = 1\text{.)}$$

*Nhận xét:* Bài này được nhiều bạn tham gia giải và đa số có lời giải tốt.

## Bài 6/121

**Đề bài.** Cho góc $xAy$ và một điểm $M$ chuyển động trong góc đó sao cho $MH + MK = l$ ($l$ là độ dài cho trước) trong đó $H, K$ là chân các đường vuông góc hạ từ $M$ xuống $Ax, Ay$. Hãy chứng minh rằng đường tròn ngoại tiếp tứ giác $AMHK$ đi qua một điểm cố định thứ hai khác $A$.

*Lời giải (của Đặng Trường Sơn — lớp 11 chuyên toán trường ĐHTH Hà Nội, và Đoàn Tuấn Minh — lớp 12 chuyên toán, trường Nguyễn Trãi, Vũ Thư, Thái Bình):*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-03-bai6-h1.svg' | relative_url }}" alt="Hình 1 (Bài 6/121): Góc xAy, tam giác cân ABC cố định và đường tròn ngoại tiếp tứ giác AMHK đi qua P">
  <figcaption>Hình 1</figcaption>
</figure>

Từ $M$ ta dựng đường thẳng vuông góc với phân giác góc $A$; đường thẳng đó cắt $Ax$ ở $B$ và cắt $Ay$ ở $C$.

Rõ ràng tam giác $ABC$ là tam giác cân, tức là $AB = AC$.

Dựng đường cao $BL$ của tam giác $ABC$, ta có $BL$ bằng hai lần diện tích tam giác $ABC$ chia cho $AC$. Nhưng diện tích tam giác $ABC$ bằng diện tích tam giác $AMB$ cộng với diện tích tam giác $AMC$. Từ đó suy ra hai lần diện tích tam giác $ABC$ bằng $MH \cdot AB + MK \cdot AC = (MH + MK) \cdot AC$. Suy ra $BL = MH + MK = l$ không đổi, do đó tam giác $ABC$ là cố định. Đường tròn ngoại tiếp tứ giác $AHMK$ có đường kính $AM$. Trung điểm $P$ của $BC$ nhìn $AM$ dưới một góc vuông nên $P$ phải nằm trên đường tròn đó. Điều đó có nghĩa là đường tròn ngoại tiếp tứ giác $AHMK$ luôn đi qua điểm cố định $P$.

*Nhận xét:* Bài này cũng được nhiều bạn tham gia giải và nói chung đều giải đúng. Các bạn: *Phạm Xuân Hải* (8A Chu Văn An, Hà Nội); *Võ Đại Hoài Đức* (9A1 Hà Huy Tập, thành phố Hồ Chí Minh); *Đỗ Quang Đại* và *Phạm Thanh Phương* (10 CT ĐHSP 1 Hà Nội); *Trần Nam Dũng* (10 chuyên toán Phan Chu Trinh, Đà Nẵng); *Bùi Hoàng Quân*, *Trần Thanh Trúc*, *Trần Tuấn Hiệp* (11 CT ĐHSP 1 Hà Nội); *Nguyễn Trọng Tuấn* (12C An Khê Gia Lai – Kon Tum); *Ngô Gia Khánh* (12 chuyên toán ĐHSP 1 Hà Nội); *Lê Văn Thanh* (lớp 12 trường trung học Núi Thành) cũng có lời giải tốt.

## Bài 7/121

**Đề bài.** Trong một hình tứ diện đều cạnh bằng $a$ có hai hình cầu nằm trọn bên trong.

1. Tính bán kính mỗi hình cầu trong trường hợp tổng bán kính của hai hình cầu đó đạt giá trị lớn nhất.
2. Chứng minh rằng trong trường hợp tổng bán kính của hai hình cầu đạt giá trị lớn nhất thì tổng thể tích của chúng cũng đạt giá trị lớn nhất.

*Lời giải.*

1. Ta dễ dàng chứng minh được rằng trong trường hợp tổng hai bán kính của hai hình cầu đạt giá trị lớn nhất thì hai hình cầu phải tiếp xúc với nhau và mỗi hình cầu phải tiếp xúc với ít nhất ba mặt của tứ diện.

Không mất tổng quát ta có thể giả sử một hình cầu tâm $O_1$, bán kính $r_1$ tiếp xúc với ba mặt của góc tam diện đỉnh $B$ và một hình cầu tâm $O_2$, bán kính $r_2$ tiếp xúc với ba mặt của góc tam diện đỉnh $C$ và hai hình cầu đó tiếp xúc với nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-03-bai7-h1.svg' | relative_url }}" alt="Hình 1 (Bài 7/121): Tứ diện đều ABCD với tâm O và tâm hai hình cầu O1, O2">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $O$ là tâm của tứ diện thì $O_1$ nằm trên $BO$ và $O_2$ nằm trên $CO$. Dễ thấy rằng

$$\begin{cases}
O_1 O_2 = r_1 + r_2, \\
r_1 = \alpha BO_1, \\
r_2 = \alpha CO_2,
\end{cases} \tag{*}$$

trong đó $\alpha$ bằng $\sin$ của góc lập bởi một đường cao của tứ diện với một mặt bên.

Hai hình cầu có vai trò như nhau nên có thể giả sử $r_1 \ge r_2$.

Ta chứng minh $r_1 + r_2$ có giá trị lớn nhất khi $O_1$ trùng với $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-03-bai7-h2.svg' | relative_url }}" alt="Hình 2 (Bài 7/121): Tam giác OBC biểu diễn vị trí O1, O2 và P">
  <figcaption>Hình 2</figcaption>
</figure>

Khi $O_1$ trùng với $O$ thì $O_2$ có vị trí $P$. Gọi $r_1^0, r_2^0$ là bán kính hai hình cầu ứng với các vị trí đó thì

$$OP = r_1^0 + r_2^0.$$

Ta chứng minh với vị trí khác tùy ý thì

$$r_1 + r_2 < r_1^0 + r_2^0,$$

tức là chứng minh nếu $O_1, O_2$ là vị trí khác tùy ý của tâm hai hình cầu thì

$$O_1 O_2 < OP.$$

Thật vậy, nếu $O_1 O_2 \ge OP$ thì

$$\begin{aligned}
r_1 + r_2 &\ge r_1^0 + r_2^0 \\
\Leftrightarrow r_2 - r_2^0 &\ge r_1^0 - r_1 \\
\Leftrightarrow \alpha(CO_2 - CP) &\ge \alpha(BO - BO_1) \quad (\text{do } (*)) \\
\Leftrightarrow \alpha PO_2 &\ge \alpha O_1 O \\
\Leftrightarrow PO_2 &\ge O_1 O \\
\Leftrightarrow PO_2 + O_2 O &\ge O_1 O + O_2 O,
\end{aligned}$$

do đó

$$OP = PO_2 + O_2 O \ge O_1 O + O_2 O > O_1 O_2.$$

$O_1 O_2$ vừa lớn hơn hay bằng $OP$ vừa nhỏ hơn $OP$ là điều vô lý. Vậy $O_1 O_2 < OP$, ta có điều phải chứng minh.

Với vị trí để tổng hai bán kính của hai hình cầu đạt giá trị lớn nhất đó thì dễ chứng minh được

$$\begin{aligned}
r_1 &= r_1^0 = \frac{AH}{4} = \frac{a}{2\sqrt{6}}, \\
r_2 &= r_2^0 = \frac{AH}{8} = \frac{a}{4\sqrt{6}}.
\end{aligned}$$

2. Để chứng minh tổng thể tích hai hình cầu đạt giá trị lớn nhất ta chỉ cần chứng minh

$$\begin{aligned}
(r_1^0)^3 + (r_2^0)^3 &> r_1^3 + r_2^3 \\
\Leftrightarrow (r_1^0 + r_2^0)\bigl((r_1^0)^2 + (r_2^0)^2 - r_1^0 r_2^0\bigr) &> (r_1 + r_2)(r_1^2 + r_2^2 - r_1 r_2).
\end{aligned}$$

Ta đã có $r_1^0 + r_2^0 > r_1 + r_2$ nên chỉ cần chứng minh

$$(r_1^0)^2 + (r_2^0)^2 - r_1^0 r_2^0 > r_1^2 + r_2^2 - r_1 r_2. \tag{1}$$

Dễ thấy

$$r_1^0 - r_2^0 > r_1 - r_2, \tag{2}$$

do đó

$$\begin{aligned}
(r_1^0 + r_2^0)^2 + (r_1^0 - r_2^0)^2 &> (r_1 + r_2)^2 + (r_1 - r_2)^2 \\
\Rightarrow (r_1^0)^2 + (r_2^0)^2 &> r_1^2 + r_2^2.
\end{aligned} \tag{3}$$

— Nếu $r_1^0 r_2^0 \le r_1 r_2$ thì do $(3)$ nên $(1)$ được chứng minh.

— Nếu $r_1^0 r_2^0 > r_1 r_2$ thì đưa $(1)$ về bất đẳng thức tương đương

$$(r_1^0 - r_2^0)^2 + r_1^0 r_2^0 > (r_1 - r_2)^2 + r_1 r_2. \tag{1'}$$

Do $(2)$ nên $(1')$ được chứng minh.

*Nhận xét:* Số bạn tham gia giải bài này không nhiều. Trong số các bạn tham gia giải bài này thì các bạn sau đây có lời giải tốt hơn cả: *Đặng Trường Sơn* (11 chuyên toán, ĐHTH Hà Nội), *Bùi Hoàng Quân* và *Trần Tuấn Hiệp* (11 chuyên toán, ĐHSP 1 Hà Nội).

*P.Q.G.*

## Bài 8/121

**Đề bài.** Cho tứ diện $ABCD$. Tìm trong không gian một điểm $M$ sao cho bốn tứ diện sau đây là tương đương (nghĩa là có thể tích bằng nhau): $MBCD$, $MCDA$, $MDAB$ và $MABC$.

*Lời giải.*

a) *Phân tích.* Giả sử $M$ là một điểm trong không gian thỏa mãn các điều kiện của bài toán, nghĩa là:

$$v(MBCD) = v(MCDA) = v(MDAB) = v(MABC),$$

trong đó $v$ là ký hiệu của thể tích.

Mỗi đẳng thức ở trên xác định cho ta một quỹ tích của $M$, quỹ tích này là một mặt phẳng trừ một đường thẳng chứa một cạnh của tứ diện đã cho. Thật vậy, ta xét một trong các quỹ tích đó: $v(MBCD) = v(MCDA)$. Đẳng thức này chứng tỏ rằng mặt phẳng $(MCD)$ cách đều hai điểm $A$ và $B$. Từ đó suy ra mặt phẳng $(MCD)$ đi qua trung điểm của đoạn $AB$ hoặc mặt phẳng $(MCD)$ song song với đường thẳng $(AB)$ tùy theo mặt phẳng $(MCD)$ chia rẽ hay không chia rẽ cặp điểm $A, B$. Một cách tổng quát, mỗi đẳng thức (điều kiện) trên chứng tỏ rằng điểm $M$ nằm trên một mặt phẳng chứa một cạnh, và hoặc đi qua trung điểm của cạnh đối diện, hoặc song song với cạnh đối diện (chú ý rằng $M$ không nằm trên một cạnh nào của tứ diện đã cho). Do đó, điểm $M$ phải tìm là tương giao của ba quỹ tích, ở đây là giao điểm của ba mặt phẳng. Mỗi mặt phẳng này thuộc một trong hai loại:

— Mặt phẳng chứa một cạnh và đi qua trung điểm của cạnh đối diện, ta gọi mặt phẳng này là *mặt trung diện* của tứ diện đã cho. Một tứ diện có tất cả $6$ mặt trung diện.

— Mặt phẳng chứa một cạnh và song song với cạnh đối diện. Có tất cả $6$ mặt phẳng như vậy, bao gồm ba cặp mặt phẳng song song. Dễ thấy rằng, ba cặp mặt phẳng song song này xác định cho ta một hình hộp, mỗi mặt của hình hộp này chứa một cạnh của tứ diện đã cho. Ta gọi hình hộp này là *hình hộp ngoại tiếp* tứ diện đã cho, ngược lại, tứ diện gọi là nội tiếp hình hộp.

b) Từ đó suy ra cách dựng điểm $M$ như sau. Dựng các mặt trung diện và hình hộp $AB'DC' \cdot D'CA'B$ ngoại tiếp tứ diện $ABCD$ đã cho (sáu mặt phẳng, mỗi mặt chứa một cạnh và song song với cạnh đối diện của tứ diện $ABCD$, cắt nhau tại $8$ đỉnh của một hình hộp, trong đó có $4$ đỉnh của tứ diện đã cho). Ba mặt phẳng nào đó trong số $12$ mặt phẳng vừa dựng được nếu cắt nhau tại một điểm không nằm trên một đường thẳng chứa một cạnh nào của tứ diện $ABCD$ thì đó là một điểm $M$ cần tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/124/figures/fig-03-bai8-h1.svg' | relative_url }}" alt="Hình 1 (Bài 8/121): Hình hộp AB'DC'.D'CA'B ngoại tiếp tứ diện ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

c) Dễ dàng chứng minh rằng điểm $M$ dựng được như trên thỏa mãn các điều kiện của đầu bài (vì rằng mỗi mặt phẳng như thế, trừ một đường thẳng chứa một cạnh của tứ diện là một quỹ tích của điểm $M$ như phần a) ở trên đã chỉ rõ).

d) *Biện luận.* Vì rằng sáu mặt trung diện của một tứ diện đồng quy tại một điểm, là trọng tâm $G$ của tứ diện, nên kết quả là: Có tất cả $5$ điểm thỏa mãn đề bài. Đó là trọng tâm $G$ của tứ diện $ABCD$ và $4$ điểm nữa là các đỉnh $A', B', C', D'$ lần lượt là đối chéo của các đỉnh $A, B, C, D$ của hình hộp $AB'DC' \cdot D'CA'B$ ngoại tiếp tứ diện đã cho.

Trọng tâm $G$ chia tứ diện đã cho thành bốn tứ diện nhỏ tương đương và có thể tích bằng $1/4$ thể tích của tứ diện $ABCD$. Còn một trong các điểm $A', B', C', D'$ thì tạo nên bốn tứ diện tương đương với tứ diện $ABCD$ đã cho.

*N.Đ.P.*

## Bài 9/121

**Đề bài.** Cho $3n$ số tự nhiên $a_1, a_2, \dots, a_n$, $b_1, b_2, \dots, b_n$, $c_1, c_2, \dots, c_n$, trong đó $a_1, a_2, \dots, a_n$ khác không. Tìm giá trị nhỏ nhất của hàm số

$$f(x_1, x_2, \dots, x_n) = (a_1 x_1 + b_1)^2 + (a_2 x_2 + b_2)^2 + \dots + (a_n x_n + b_n)^2 + (c_1 x_1 + c_2 x_2 + \dots + c_n x_n)^2.$$

*Lời giải.* Theo bất đẳng thức Côsi – Bunhiakôpxki, ta có:

$$\begin{aligned}
\left(\frac{c_1 b_1}{a_1} + \frac{c_2 b_2}{a_2} + \dots + \frac{b_n c_n}{a_n}\right)^2
&= \left[\frac{c_1}{a_1}(a_1 x_1 + b_1) + \frac{c_2}{a_2}(a_2 x_2 + b_2) + \dots + \frac{c_n}{a_n}(a_n x_n + b_n) - (c_1 x_1 + c_2 x_2 + \dots + c_n x_n)\right]^2 \\
&\le \left(\frac{c_1^2}{a_1^2} + \frac{c_2^2}{a_2^2} + \dots + \frac{c_n^2}{a_n^2} + 1\right) f(x_1, x_2, \dots, x_n).
\end{aligned}$$

Vì vậy

$$f(x_1, x_2, \dots, x_n) \ge \frac{\left(\dfrac{b_1 c_1}{a_1} + \dfrac{b_2 c_2}{a_2} + \dots + \dfrac{b_n c_n}{a_n}\right)^2}{1 + \dfrac{c_1^2}{a_1^2} + \dfrac{c_2^2}{a_2^2} + \dots + \dfrac{c_n^2}{a_n^2}}.$$

Để chứng tỏ rằng vế phải là giá trị nhỏ nhất của $f(x_1, x_2, \dots, x_n)$, ta cần chứng tỏ rằng dấu đẳng thức có thể xảy ra: quả vậy, dấu đẳng thức xảy ra khi ta có

$$\frac{a_1 x_1 + b_1}{\dfrac{c_1}{a_1}} = \dots = \frac{a_n x_n + b_n}{\dfrac{c_n}{a_n}} = -(c_1 x_1 + c_2 x_2 + \dots + c_n x_n)$$

(với quy ước nếu mẫu số nào bằng không thì tử số tương ứng bằng không). Giải hệ trên, ta thấy quả thật có nghiệm:

$$x_i = \frac{\dfrac{c_i}{a_i^2} \left(\dfrac{b_1 c_1}{a_1} + \dfrac{b_2 c_2}{a_2} + \dots + \dfrac{b_n c_n}{a_n}\right)}{1 + \dfrac{c_1^2}{a_1^2} + \dfrac{c_2^2}{a_2^2} + \dots + \dfrac{c_n^2}{a_n^2}} - \frac{b_i}{a_i} \qquad (i = 1, 2, \dots, n).$$

Các bạn: *Đỗ Quang Đại*, *Phạm Thanh Phương* (lớp 10), *Trần Tuấn Hiệp*, *Bùi Hoàng Quân*, *Trần Thanh Trúc* (lớp 11 ĐHSP 1 Hà Nội), *Đặng Trường Sơn* (11 chuyên toán ĐHTH Hà Nội), *Huỳnh Văn Mỹ* (11 Hoàng Hoa Thám, T.P. Hồ Chí Minh) đã có lời giải đúng.

## Bài 10/121

**Đề bài.** Tìm giá trị lớn nhất $P_{\max}$ của tích $P = a_1 a_2 \dots a_n$, trong đó $a_1, a_2, \dots, a_n$ là $n$ số tự nhiên có tổng $a_1 + a_2 + \dots + a_n = N$, với $n, N$ là hai số tự nhiên cho trước, $N \ge n$.

*Lời giải.* Lấy $N$ chia cho $n$, kết quả của phép chia là $N = np + r$ với $r$ nguyên, $0 \le r \le n - 1$. Thế thì

$$P_{\max} = p^{n-r}(p + 1)^r$$

ứng với bộ số

$$\underbrace{(p, p, \dots, p}_{n-r \text{ số}},\; \underbrace{p+1, \dots, p+1)}_{r \text{ số}}. \tag{1}$$

Quả vậy, nếu $r = 0$, tức là $N$ chia hết cho $n$, thì theo bất đẳng thức Côsi

$$a_1 a_2 \dots a_n \le \left(\frac{a_1 + a_2 + \dots + a_n}{n}\right)^n = (N/n)^n = p^n,$$

dấu đẳng thức chỉ xảy ra khi $a_1 = a_2 = \dots = a_n = p$.

Giả sử $N$ không chia hết cho $n$, tức là $r \ge 1$. Ta hãy xét một bộ $n$ số tự nhiên $(a_1, a_2, \dots, a_n)$ có tổng $a_1 + a_2 + \dots + a_n = N$ và có tích $P = a_1 a_2 \dots a_n$ lớn nhất. Vì $N$ không chia hết cho $n$, nên $n$ số $a_1, a_2, \dots, a_n$ không thể đồng thời bằng nhau. Ta hãy chứng tỏ rằng

$$\max_{i \ne j} |a_i - a_j| = 1. \tag{2}$$

Quả vậy, giả thiết trái lại: ta có thể coi rằng $a_1 - a_2 \ge 2$. Khi đó đặt

$$a_1' = a_1 - 1, \qquad a_2' = a_2 + 1,$$

ta được $a_1' + a_2' = a_1 + a_2$ và đồng thời

$$a_1' a_2' = (a_1 - 1)(a_2 + 1) = a_1 a_2 + a_1 - a_2 - 1 \ge a_1 a_2 + 1.$$

Thành thử bộ số $(a_1 - 1, a_2 + 1, a_3, \dots, a_n)$ có tổng bằng $N$ và có tích

$$a_1' a_2' a_3 \dots a_n \ge (a_1 a_2 + 1) a_3 \dots a_n > P,$$

trái với giả thiết bộ $(a_1, a_2, \dots, a_n)$ có tổng bằng $N$ và có tích $P$ lớn nhất.

Từ điều kiện $(2)$, ta suy ra rằng các số $a_1, a_2, \dots, a_n$ chỉ có thể có giá trị là một trong hai số nguyên dương, hai số này có hiệu bằng $1$. Vì $N = np + r$ với $1 \le r \le n - 1$, nên

$$np < N < n(p + 1).$$

Vậy hai số nguyên ấy phải là $p$ và $p + 1$.

Giả thiết trong các số $a_1, a_2, \dots, a_n$ có $x$ số bằng $p$ và $y$ số bằng $p + 1$. Khi đó ta có

$$\begin{cases}
px + (p + 1)y = N, \\
x + y = n.
\end{cases}$$

Nhân phương trình thứ hai với $p$, và nhớ rằng $N = np + r$, thì suy ra

$$y = r, \qquad x = n - r.$$

Vậy bộ $n$ số tự nhiên $(a_1, a_2, \dots, a_n)$ có tổng bằng $N$ và có tích $P$ lớn nhất, là bộ có $n - r$ số bằng $p$ và $r$ số bằng $p + 1$, đó là bộ $(1)$ đã nêu ở trên.

*Nhận xét:* Bài toán này được rất nhiều bạn hưởng ứng và gửi lời giải. Đáng tiếc là có nhiều bạn hiểu nhầm đầu bài, coi rằng $a_1, a_2, \dots, a_n$ là những số *dương* (điều kiện của bài toán là: số *nguyên dương*), nên đã đi đến «đáp số» một cách quá dễ dàng: $a_1 = a_2 = \dots = a_n = N/n$ (!). Đối với các bạn có đáp số đúng, phần đông lập luận hơi dài dòng, không được trong sáng và đầy đủ.

*P.Đ.C.*

## Danh sách các bạn gửi lời giải các bài toán ra trong số báo 121

- **Vĩnh Phú:** *Ngô Ngọc Anh* (11E Hùng Vương).
- **Quảng Ninh:** *Phạm Khương* (11B7 Hồng Gai), *Nguyễn Xuân Thủy* (Tiên Yên).
- **Hà Nội:** *Hồ Tiến Đạt*, *Phạm Xuân Hải* (8A Chu Văn An), *Trần Mạnh Cương* (10A Đan Phượng), *Chử Ngọc Hoa* (10C Cao Bá Quát), *Nguyễn Anh Tuấn A* (11H Thăng Long).
- **Hải Hưng:** *Nguyễn Đức Nam* (11D Văn Lâm).
- **Hải Phòng:** *Nguyễn Thị Sơn* (10CT Thái Phiên).
- **Hà Sơn Bình:** *Đào Anh Bình*, *Nguyễn Hoài Anh* (11E Nguyễn Huệ).
- **Thái Bình:** *Đoàn Tuấn Minh* (12CT Nguyễn Trãi, Vũ Thư).
- **Thanh Hóa:** *Nguyễn Toàn Quyền* (12CT Hàm Rồng).
- **Quảng Nam – Đà Nẵng:** *Trần Nam Dũng* (10/2 Phan Châu Trinh), *Nguyễn Thanh Dương* (11/1 Phan Châu Trinh), *Quốc Hưng* (12B Thái Phiên).
- **Nghĩa Bình:** *Lương Bá Duy* (10B1 Trần Quốc Tuấn, Quảng Ngãi), *Đặng Vĩnh Hưng* (11I Qui Nhơn).
- **Gia Lai – Kon Tum:** *Đỗ Hữu Tiến* (10 Pleiku I), *Nguyễn Trọng Tuấn* (12 An Khê).
- **Đồng Nai:** *Nguyễn Quang Tiến* (10 Ô Ngô Quyền), *Phạm Xuân Hiệp* (11 Ô Ngô Quyền).
- **Sông Bé:** *Tạ Văn Tin* (11A Dĩ An).
- **Thành phố Hồ Chí Minh:** *Võ Đại Hoài Đức* (9A1 Hà Huy Tập, Bình Thạnh), *Nguyễn Quốc Dân* (10A Trưng Vương), *Nguyễn Kỳ Tân* (11P3 Trưng Vương), *Nguyễn Linh Vũ* (11P5 Trưng Vương), *Huỳnh Văn Mỹ* (11A2 Hoàng Hoa Thám), *Phạm Thiện Minh* (12B Nguyễn Trãi).
- **Bến Tre:** *Nguyễn Văn Kiêm* (11A Mỏ Cày).
- **Hậu Giang:** *Nguyễn Thanh Quang* (10P1 Hoàng Diệu, Sóc Trăng).
- **Minh Hải:** *Đỗ Văn Hiển* (12B).
- **Đại học Tổng hợp Hà Nội:** *Đặng Trường Sơn* (11CT).
- **Đại học Sư phạm 1 Hà Nội:** *Đỗ Quang Đại* và *Phạm Thanh Phương* (10CT), *Trần Tuấn Hiệp*, *Trần Thanh Trúc*, *Bùi Hoàng Quân* (11CT), *Ngô Gia Khánh* (12CT).
- **Và:** *Lê Văn Thanh* (lớp 12 Núi Thành).

*Ghi chú:* Ngoài danh sách trên, còn một số bạn hiện không là học sinh phổ thông cũng gửi lời giải đến Tòa soạn.

Về lời giải các bài toán ra trong số báo 120, ngoài danh sách đã đăng trong số báo 123, còn một số bạn gửi lời giải sau Tòa soạn vẫn tiếp nhận số bài gửi sau của các bạn học sinh làm bài dự thi giải toán 1981 – 1982.
