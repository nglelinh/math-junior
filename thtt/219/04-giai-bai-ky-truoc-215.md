---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/215 – Bài T10/215 và L1/215 – L2/215)"
slug: "04-giai-bai-ky-truoc-215"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 219
month: "9"
year: 1995
magazine_pages: "4–9"
pages: "4–9"
lang: vi
permalink: /thtt/219/04-giai-bai-ky-truoc-215/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/215

**Đề bài:** Tìm tám chữ số tận cùng của $5^{1995}$.

### Lời giải

Ta có:
$$5^{1995} = 5^{11}(5^{1984} - 1) + 5^{11}.$$

Ta sẽ chứng minh $5^{11}(5^{1984} - 1)$ chia hết cho $10^8$ để suy ra các số $5^{1995}$ và $5^{11}$ có cùng 8 chữ số cuối tương ứng như nhau.

Thật vậy, bằng cách áp dụng liên tiếp $a^2 - b^2 = (a - b)(a + b)$, ta có:
$$5^{1984} - 1 = (5^{31} - 1)(5^{31} + 1)(5^{62} + 1)(5^{124} + 1)(5^{248} + 1)(5^{496} + 1)(5^{992} + 1).$$

Mà $5^{31} - 1 \;\vdots\; 4$ và $5^k + 1 \;\vdots\; 2\;\forall k \in \mathbb{N}$. Suy ra $5^{1984} - 1$ chia hết cho $2^8$.

Vậy $5^{11}(5^{1984} - 1) \;\vdots\; 5^8 \cdot 2^8 = 10^8$.

Vậy tám chữ số cuối cần tìm là $48828125$ ($= 5^{11}$).

**Nhận xét:** Tòa soạn nhận được 110 bài giải, trong đó có 11 bài sai (10 bài sai đáp số, 1 bài chứng minh sai công thức tổng quát). Một số bạn có lời giải tốt đến từ Vĩnh Phú, Nghệ An, Thanh Hóa, Quảng Bình và Trà Vinh (như Đào Mạnh Thắng, Nguyễn Thịnh, Lương Hữu Tình, Trần Chí Hòa, Phạm Thế Nhật Trường).

*— Đặng Viễn*

---

## Bài T2/215

**Đề bài:** Cho hệ phương trình:
$$\begin{cases} x - 3y - 3 = 0 & (1) \\ x^2 + y^2 - 2x - 2y - 9 = 0 & (2) \end{cases}$$
Gọi $(x_1, y_1)$ và $(x_2, y_2)$ là hai nghiệm của hệ trên. Hãy tính $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$.

### Lời giải

*(Của Nguyễn Văn Quang, 8D, Năng khiếu TP Thanh Hóa)*

Từ $(1)$ suy ra $x = 3(y + 1)\;(3)$. Thay $x$ ở $(3)$ vào $(2)$ ta có:
$$5y^2 + 5y - 3 = 0. \tag{4}$$

Do $(x_1, y_1)$ và $(x_2, y_2)$ là hai nghiệm của hệ phương trình trên nên $y_1$ và $y_2$ cũng là nghiệm của $(4)$. Theo định lí Vi-ét ta có:
$$y_1 + y_2 = -\frac{5}{5} = -1, \qquad y_1 y_2 = -\frac{3}{5}.$$

Mặt khác từ $(3)$ ta suy ra $x_1 - x_2 = 3(y_1 - y_2)$. Vậy:
$$\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} = \sqrt{10(y_1 - y_2)^2}.$$

Nhưng ta có:
$$(y_1 - y_2)^2 = (y_1 + y_2)^2 - 4y_1 y_2 = 1 + \frac{12}{5} = \frac{17}{5}.$$

Cuối cùng ta tính được:
$$\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} = \sqrt{10 \cdot \frac{17}{5}} = \sqrt{34}.$$

**Nhận xét:** Rất nhiều bạn trên cả nước giải tốt bài toán này (tiêu biểu từ các trường năng khiếu, chuyên ở Hà Bắc, Vĩnh Phú, Hà Nội, Hải Phòng, Thái Bình, Ninh Bình, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Nam – Đà Nẵng, Quảng Ngãi, Đắk Lắk, Đồng Nai và Vĩnh Long).

*— Tố Nguyên*

---

## Bài T3/215

**Đề bài:** Cho dãy số $a_1, a_2, \dots, a_n$ thỏa mãn
$$a_n = \frac{2}{(2n + 1)(\sqrt{n} + \sqrt{n + 1})} \quad (n \in \mathbb{N},\; n > 0).$$
Chứng minh rằng:
$$S_n = a_1 + a_2 + \dots + a_n < \frac{n}{n + 2}.$$

### Lời giải

*(Của bạn Cao Quốc Hiệp, 9T Hoằng Hóa)*

Ta có:
$$a_n = \frac{2}{(2n + 1)(\sqrt{n} + \sqrt{n + 1})} = \frac{2(\sqrt{n + 1} - \sqrt{n})}{\sqrt{4n^2 + 4n + 1}} < \frac{2(\sqrt{n + 1} - \sqrt{n})}{2\sqrt{n(n + 1)}} = \frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n + 1}}.$$

Từ đó:
$$S_n < 1 - \frac{1}{\sqrt{n + 1}} = 1 - \frac{2}{\sqrt{4n + 4}} < 1 - \frac{2}{\sqrt{n^2 + 4n + 4}} = 1 - \frac{2}{n + 2} = \frac{n}{n + 2}.$$

**Nhận xét:** Nhiều bạn giải tốt bài toán này đến từ Hà Nội, Long An, Vĩnh Phú, Quảng Bình, Nam Hà, Nghệ An, Hà Tĩnh, Quảng Ngãi và Ninh Bình.

*— Đặng Hùng Thắng*

---

## Bài T4/215

**Đề bài:** Cho tam giác $ABC$ và một đường tròn tâm $O$ đi qua $A$ và $C$. Gọi $K$ và $N$ là các giao điểm của đường tròn $(O)$ với các cạnh $AB, BC$ tương ứng. Đường tròn tâm $O_1, O_2$ ngoại tiếp $\triangle ABC$ và $\triangle KBN$ cắt nhau tại $B$ và $M$. Chứng minh rằng $O_1 O_2 \parallel OM$.

### Lời giải

Nối $M$ với $K$, $C$ với $O$, $K$ với $O$ và $K$ với $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-03-t4-215.svg' | relative_url }}" alt="Tam giác ABC cùng các đường tròn (O), (O1), (O2) cắt nhau tại M">
  <figcaption>Hình vẽ Bài T4/215</figcaption>
</figure>

Ta có:
$$\widehat{KOC} = 2\widehat{KAC}. \tag{1}$$

Lại có:
$$\widehat{KMC} = \widehat{KMB} - \widehat{BMC} = (180^\circ - \widehat{KNB}) - \widehat{BMC}$$
(do tứ giác $BMKN$ nội tiếp). Mặt khác tứ giác $AKNC$ nội tiếp nên $\widehat{KAC} = \widehat{KNB}$.

Từ đó:
$$\widehat{KMC} = (180^\circ - \widehat{KAC}) - \widehat{BAC} = 180^\circ - 2\widehat{BAC}. \tag{2}$$

Cộng $(1)$ và $(2)$ ta có $\widehat{KOC} + \widehat{KMC} = 180^\circ$. Do đó tứ giác $MKOC$ nội tiếp.

Suy ra $\widehat{OMC} = \widehat{OKC}$.

Mà $\widehat{OKC} = \dfrac{180^\circ - \widehat{KOC}}{2} = 90^\circ - \widehat{BAC}$ (theo $(1)$) $\Rightarrow \widehat{OMC} = 90^\circ - \widehat{BAC}$.

Lại có $\widehat{BMC} = \widehat{BAC}$. Do đó $\widehat{OMC} + \widehat{CMB} = 90^\circ$ hay $OM \perp BM$.

Dễ thấy $O_1 O_2 \perp BM$. Vậy $O_1 O_2 \parallel OM$.

**Nhận xét:** Rất nhiều học sinh lớp 7–9 từ Quảng Ninh, Hải Phòng, Hà Bắc, Vĩnh Phú, Hà Nội, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Nam – Đà Nẵng, Quảng Ngãi, Đắk Lắk, Đồng Nai, TP. Hồ Chí Minh và Vĩnh Long đã gửi lời giải tốt cho bài toán này.

*— Vũ Kim Thủy*

---

## Bài T5/215

**Đề bài:** Cho tam giác $ABC$. Hai điểm $M$ và $N$ theo thứ tự di động trên hai cạnh $AB$ và $AC$ sao cho $BN = CM$. Gọi $T$ là giao điểm của $BN$ và $CM$. Chứng minh rằng đường phân giác trong của góc $BTC$ luôn luôn đi qua một điểm cố định.

### Lời giải

Dựng hình bình hành $BACD$. Do $\triangle ABC$ đã cho nên $D$ xác định và do đó cố định $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-04-t5-215.svg' | relative_url }}" alt="Hình bình hành BACD với BN = CM và các đường cao DI, DK">
  <figcaption>Hình vẽ Bài T5/215</figcaption>
</figure>

Gọi $S$ là diện tích hình bình hành $ACDB$. Ta có:
$$S_{(NBD)} = S_{(CBD)} = \frac{S}{2} \quad (\text{vì } BD \parallel AC),$$
$$S_{(MCD)} = S_{(BCD)} = \frac{S}{2} \quad (\text{vì } AB \parallel CD).$$

Vậy $S_{(NBD)} = S_{(MCD)}$.

Hơn nữa các tam giác $NBD, MCD$ lại có $NB = MC$ (gt) nên các đường cao tương ứng là $DI, DK$ phải bằng nhau. Vậy $D$ nằm trên đường phân giác một góc tạo bởi hai đường thẳng $BN, CM$ $(2)$.

Mặt khác, do $M, N$ lần lượt di động trên các cạnh $AB, AC$ nên giao điểm $T$ của $BN, CM$ nằm trong $\triangle ABC$, suy ra tứ giác $BTCD$ lồi và các đường chéo $BC, TD$ cắt nhau tại điểm $E$ nằm giữa $B, C$, hay tia $TD$ nằm giữa hai tia $TB, TC$ $(3)$.

Kết hợp $(3)$ với $(2)$, ta có $TD$ là tia phân giác của góc $BTC$; kết hợp với $(1)$ ta có đpcm.

**Nhận xét:** Có 1 lời giải sai cho rằng điểm cố định cần tìm là trung điểm của $BC$, còn lại đều giải đúng. Các lời giải tốt tiêu biểu thuộc về Nguyễn Thị Phương Thảo (Hà Nội), Nguyễn Tấn Quân (Gia Lai), Hồ Bảo Lân (Bà Rịa), Mai Ngọc Kha (Nam Định) và Nguyễn Tuấn Anh (Vũng Tàu).

*— Đặng Viễn*

---

## Bài T6/215

**Đề bài:** $a, b$ là các số thực thỏa mãn $4b > a^2$. Hai dãy số $\{a_n\}_{n=0}^{\infty}$ và $\{b_n\}_{n=0}^{\infty}$ được xác định như sau:
$$a_0 = a, \quad b_0 = b \quad \text{và} \quad b_{n+1} = b_n^2, \quad a_{n+1} = 2b_n - a_n^2 \quad (\forall n = 0, 1, 2, \dots).$$
Chứng minh rằng tồn tại một số $n \ge 0$ mà $a_n > 0$.

### Lời giải

*(Của Vũ Quang Đông, 11 CT ĐHTH Hà Nội)*

Từ $4b > a^2$ và từ cách xác định dãy $\{b_n\}$ suy ra $b_n > 0\;\forall n \in \mathbb{N}$. Từ các hệ thức xác định $\{a_n\}$ và $\{b_n\}$ ta có:
$$\frac{a_{n+1}}{2b_n} = 1 - \frac{a_n^2}{2b_n} = 1 - 2\left(\frac{a_n}{2b_{n-1}}\right)^2 \quad \forall n = 1, 2, \dots \tag{1}$$

Với mỗi $n \in \mathbb{N}$, đặt $c_n = \dfrac{a_{n+1}}{2b_n}$, từ $(1)$ ta có:
$$c_{n+1} = 1 - 2c_n^2 \quad \forall n \in \mathbb{N} \tag{2}$$
và $c_0 = \dfrac{2b - a^2}{2b}$.

Từ $4b > a^2 \Rightarrow 2b \ge 2b - a^2 > -2b \Leftrightarrow 1 \ge \dfrac{2b - a^2}{2b} > -1 \Rightarrow \exists \varphi \in (0, \pi]$ sao cho $\dfrac{2b - a^2}{2b} = -\cos\varphi$.

Với $c_0 = -\cos\varphi$, bằng quy nạp theo $n$, từ $(2)$ dễ dàng có $c_n = -\cos(2^n \varphi)\;\forall n \in \mathbb{N}$.

Do $\varphi \in (0, \pi]$ nên $\exists k \in \mathbb{N}$ sao cho $\dfrac{\pi}{2^{k+1}} < \varphi \le \dfrac{\pi}{2^k}$, hay $2^k \varphi \in \left(\dfrac{\pi}{2}, \pi\right]$. Khi đó $c_k = -\cos(2^k \varphi) > 0$ và do vậy $a_{k+1} > 0$ (đpcm).

**Nhận xét:** Cùng với bạn Đông, bạn Phạm Đình Trường (11 CT Trần Phú, Hải Phòng) cũng có lời giải tốt.

*— Nguyễn Khắc Minh*

---

## Bài T7/215

**Đề bài:** Chứng minh rằng:

a) $\dfrac{1}{1} C_n^1 C_n^0 - \dfrac{1}{3} C_n^2 C_{n+1}^1 + \dfrac{1}{5} C_n^3 C_{n+2}^2 + \dots + \dfrac{(-1)^{n-1}}{2n - 1} C_n^n C_{2n-1}^{n-1} = 1$.

b) $C_n^1 1^n - \dfrac{1}{3} C_n^2 2^n + \dfrac{1}{5} C_n^3 3^n + \dots + \dfrac{(-1)^{n-1}}{2n - 1} C_n^n n^n = \dfrac{2^n (n!)^2}{(2n)!}$.

### Lời giải

*(Của tác giả bài toán)*

Giả sử $\lambda_1, \lambda_2, \dots, \lambda_n$ là các hằng số cho trước. Xét:
$$F(x) = \frac{(x - \lambda_1)(x - \lambda_2)\dots(x - \lambda_n)}{(x + 1)(x + 2)\dots(x + n)(2x + 1)}.$$

$F(x)$ có thể biểu diễn dưới dạng:
$$F(x) = \frac{a_1}{x + 1} + \frac{a_2}{x + 2} + \dots + \frac{a_n}{x + n} + \frac{a_{n+1}}{2x + 1}. \tag{1}$$

Quy đồng mẫu số và cho $x$ lần lượt các giá trị $x = -\dfrac{1}{2}, -1, -2, \dots, -n$ ta thu được:
$$a_1 = \frac{(\lambda_1 + 1)\dots(\lambda_n + 1)}{(n - 1)!}(-1)^{n-1},$$
$$a_2 = \frac{(\lambda_1 + 2)\dots(\lambda_n + 2)}{3 \cdot (n - 2)!}(-1)^{n-2},$$
$$\dots$$
$$a_n = \frac{1}{(2n - 1)} \cdot \frac{(\lambda_1 + n)(\lambda_2 + n)\dots(\lambda_n + n)}{(n - 1)!},$$
$$a_{n+1} = \frac{(2\lambda_1 + 1)\dots(2\lambda_n + 1)}{1 \cdot 3 \cdot 5 \cdots (2n - 1)}(-1)^n.$$

Kí hiệu $\varphi(x) = \displaystyle\prod_{i=1}^{n} (x + \lambda_i)$. Từ $(1)$ cho $x = 0$ ta được:
$$\frac{\varphi(1)}{(n - 1)!}(-1)^{n-1} + \frac{\varphi(2)}{3 \cdot 2!(n - 2)!}(-1)^{n-2} + \dots + \frac{\varphi(n)}{(2n - 1)n!} + \frac{(2\lambda_1 + 1)\dots(2\lambda_n + 1)}{1 \cdot 3 \cdot 5 \cdots (2n - 1)}(-1)^n = \frac{(-1)^n \lambda_1 \dots \lambda_n}{n!}$$
hay:
$$-C_n^1 \varphi(1) + \frac{1}{3} C_n^2 \varphi(2) + \dots + \frac{(-1)^n C_n^n \varphi(n)}{2n - 1} + n! \frac{(2\lambda_1 + 1)\dots(2\lambda_n + 1)}{1 \cdot 3 \cdot 5 \cdots (2n - 1)} = \lambda_1 \lambda_2 \dots \lambda_n.$$

- Cho $\lambda_1 = 0, \lambda_2 = 1, \dots, \lambda_n = n - 1$ ta thu được đẳng thức a).
- Cho $\lambda_1 = \lambda_2 = \dots = \lambda_n = 0$ ta được đẳng thức b).

**Nhận xét:** Chỉ có hai bạn gửi lời giải, tuy nhiên lời giải của hai bạn quá dài và có chỗ chưa chính xác.

*— Đặng Hùng Thắng*

---

## Bài T8/215

**Đề bài:** Với mọi $x$ sao cho $\operatorname{tg}x, \operatorname{tg}2x, \operatorname{tg}3x$ xác định, chứng minh rằng:
$$3(\operatorname{tg}^2 x + \operatorname{tg}^2 2x + \operatorname{tg}^2 3x) \ge (\operatorname{tg}x \operatorname{tg}2x \operatorname{tg}3x)^2.$$

### Lời giải

*(Của đa số các bạn)*

Ta có:
$$\operatorname{tg}x + \operatorname{tg}2x = \operatorname{tg}3x(1 - \operatorname{tg}x \operatorname{tg}2x).$$

Do vậy:
$$\operatorname{tg}3x - \operatorname{tg}x - \operatorname{tg}2x = \operatorname{tg}x \operatorname{tg}2x \operatorname{tg}3x.$$

Áp dụng bất đẳng thức Bunhiacôpxki, ta được:
$$(\operatorname{tg}x \operatorname{tg}2x \operatorname{tg}3x)^2 = (\operatorname{tg}3x - \operatorname{tg}x - \operatorname{tg}2x)^2 \le (1^2 + 1^2 + 1^2)(\operatorname{tg}^2 3x + \operatorname{tg}^2 x + \operatorname{tg}^2 2x) \quad \text{(đpcm)}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $\operatorname{tg}x = \operatorname{tg}2x = -\operatorname{tg}3x \Rightarrow x = k\pi$ ($k \in \mathbb{Z}$).

**Nhận xét:** Có rất đông bạn đọc trên khắp cả nước gửi lời giải đúng cho bài toán này (từ Vũng Tàu, Phú Yên, Quảng Bình, Bình Thuận, Huế, Khánh Hòa, Đắk Lắk, Bắc Thái, Hà Tây, TP. Hồ Chí Minh, Hòa Bình, Tiền Giang, Quy Nhơn, Quảng Trị, Hải Hưng, Nam Hà, Vĩnh Phú, Hải Phòng, Thái Bình, Thanh Hóa, Nghệ An, Quảng Nam – Đà Nẵng và Hà Nội).

*— Nguyễn Văn Mậu*

---

## Bài T9/215

**Đề bài:** Cho tam giác $ABC$ không cân. Đường tròn nội tiếp tam giác có tâm $O$ và tiếp xúc với các cạnh $BC, CA, AB$ tương ứng ở $A_1, B_1, C_1$. Gọi $M$ là giao điểm của đường thẳng $BC$ và đường thẳng $B_1 C_1$. Chứng minh rằng $MO$ vuông góc với $AA_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-05-t9-215.svg' | relative_url }}" alt="Tam giác ABC với đường tròn nội tiếp (O) và giao điểm M của BC, B1C1">
  <figcaption>Hình vẽ Bài T9/215</figcaption>
</figure>

### Lời giải 1

*(Của Lê Anh Tú, 10A, PTTH Liên Hà, Đông Anh, Hà Nội và Mai Đức Khoa, 12A, PTTH Ba Đình, Nga Sơn, Thanh Hóa)*

Gọi $H$ là giao điểm của $OA$ và $B_1 C_1$, thế thì $OA \perp B_1 C_1$ tại $H$. Ta có:
$$\overrightarrow{OM} \cdot \overrightarrow{AA_1} = \overrightarrow{OM}(\overrightarrow{OA_1} - \overrightarrow{OA}) = \overrightarrow{OM} \cdot \overrightarrow{OA_1} - \overrightarrow{OM} \cdot \overrightarrow{OA}$$
$$= OM \cdot OA_1 \cos\widehat{MOA_1} - OM \cdot OA \cos\widehat{MOH} = OA_1^2 - OA \cdot OH = OB_1^2 - OA \cdot OH = 0.$$

Vậy $OM \perp AA_1$ (đpcm).

**Nhận xét:**
1. Nhiều bạn cũng sử dụng véctơ để giải bài toán này, nhưng trình bày thường quá dài dòng do không nắm thật vững tính chất (hoặc định nghĩa) của tích vô hướng của hai véctơ.
2. Ngoài phương pháp véctơ, bài toán trên còn có nhiều cách giải khác, thậm chí chỉ cần sử dụng kiến thức toán phổ thông cơ sở. Sau đây là mấy cách giải khác.

### Lời giải 2

*(Của Mai Ngọc Kha, lớp 8 Toán, Trần Đăng Ninh, Nam Hà; Nguyễn Quang Lộc, 8CT, Từ Liêm, Hà Nội và nhiều bạn khác)*

Gọi $H = OA \cap B_1 C_1$, $P = OM \cap AA_1$; thế thì ta có $OA \cdot OH = OB_1^2 = OA_1^2$, hay là $\dfrac{OA_1}{OA} = \dfrac{OH}{OA_1}$ và $\triangle AOA_1 \sim \triangle A_1 OH$.

Do đó $\widehat{OAA_1} = \widehat{OA_1 H}$. Tứ giác $OA_1 MH$ nội tiếp, nên $\widehat{OA_1 H} = \widehat{OMH}$.

Suy ra $\widehat{OAA_1} = \widehat{OMH}$, cũng tức là $\widehat{PAH} = \widehat{PMH}$ và do đó $AHPM$ là tứ giác nội tiếp. Vì vậy $\widehat{APM} = \widehat{AHM} = 90^\circ$, hay $AA_1 \perp OM$.

### Lời giải 3

*(Của Nguyễn Việt Dũng, 9CT Phan Bội Châu, Nghệ An và Phan Duy Hùng, 11CT Đào Duy Từ, Quảng Bình)*

Ta có:
$$MA^2 - MO^2 = B_1 A^2 - B_1 O^2 \quad (= HA^2 - HO^2)$$
và:
$$MO^2 - MA_1^2 = OA_1^2 = OB_1^2.$$

Từ đó ta được:
$$MA^2 - MA_1^2 = AB_1^2 = OA^2 - OB_1^2, \quad \text{hay là} \quad MA^2 - MA_1^2 = OA^2 - OA_1^2.$$

Suy ra $OM \perp AA_1$.

### Lời giải 4

*(Của Hoàng Xuân Bách, 11CT ĐHSP Vinh)*

Dựng $OK \perp AA_1$ ($K \in AA_1$), kí hiệu $(O_1)$ và $(O_2)$ lần lượt là các đường tròn đường kính $OA_1$ và đường kính $OA$. Thế thì các đường thẳng $BC$, $B_1 C_1$ và $OK$ lần lượt là trục đẳng phương của các cặp đường tròn $(O)$ và $(O_1)$; $(O)$ và $(O_2)$; $(O_1)$ và $(O_2)$. Bởi vậy đường thẳng $OK$ đi qua $M = BC \cap B_1 C_1$ là tâm đẳng phương của ba đường tròn $(O), (O_1), (O_2)$, nghĩa là $OM \perp AA_1$ tại $K$.

*— Nguyễn Đăng Phát*

---

## Bài T10/215

**Đề bài:** Tứ diện $OABC$ vuông ở $O$ (tức là có góc tam diện $O(ABC)$ vuông) có đường cao $OH = h$ và ngoại tiếp một hình cầu bán kính $r$. Hỏi trong số những tứ diện vuông $OABC$, tứ diện vuông nào đạt giá trị lớn nhất của tỉ số $\dfrac{h}{r}$?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-06-t10-215.svg' | relative_url }}" alt="Tứ diện vuông OABC với các cạnh a, b, c và đường cao OH = h">
  <figcaption>Hình vẽ Bài T10/215</figcaption>
</figure>

### Lời giải

*(Dựa theo Vũ Đức Sơn, 12CT, PTTH Lương Văn Tụy, Ninh Bình)*

Đặt $OA = a, OB = b, OC = c$; thế thì giữa các đường cao $h, a, b, c$ và bán kính $r$ mặt cầu nội tiếp tứ diện $OABC$ có hệ thức sau:
$$\frac{1}{h} + \frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{1}{r}. \tag{1}$$

Mặt khác, trong tứ diện $OABC$ vuông ở $O$, lại có:
$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} = \frac{1}{h^2}. \tag{2}$$

Nhưng, theo bất đẳng thức Côsi, ta có:
$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge \frac{1}{3}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2. \tag{3}$$

Từ $(1), (2)$ và $(3)$, ta được:
$$\frac{h}{r} = 1 + h\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le 1 + h\left(\frac{\sqrt{3}}{h}\right) = 1 + \sqrt{3}.$$

Như vậy:
$$\max\frac{h}{r} = 1 + \sqrt{3} \iff a = b = c,$$
tức là khi và chỉ khi tứ diện $OABC$ là tứ diện vuông cân ở $O$.

**Nhận xét:**
1. Ở bài toán này, kiến thức hình học không gian chỉ đòi hỏi thiết lập hệ thức $(1)$ đối với một tứ diện bất kì (sử dụng phương pháp thể tích) và hệ thức $(2)$ đối với một tứ diện vuông (tương tự với một hệ thức trong tam giác vuông).
2. Nhiều bạn không biết hoặc không đưa về sử dụng $(1)$ và $(2)$ nên tính toán dài dòng.
3. Đáng tiếc rằng, có đến 13 bạn đã giải sai, không chỉ ra được giá trị lớn nhất của $\dfrac{h}{r}$ là $1 + \sqrt{3}$.

*— Nguyễn Đăng Phát*

---

## Bài L1/215

**Đề bài:** Một dòng sông rộng $l$, dòng nước chảy với vận tốc không đổi $v_1$. Người chèo thuyền theo một hướng xác định với vận tốc không đổi $v_2$ so với dòng nước. Hãy tìm khoảng thời gian sang sông, biết rằng thời gian sang sông là ngắn nhất.

### Hướng dẫn giải

Chọn hệ trục $Oxy$, với $Ox$ hướng dọc theo dòng nước, suy ra $x = (v_1 + v_2 \sin\alpha)t$ và $y = v_2 \cos\alpha \cdot t$. Từ đó:
$$t = \frac{l}{v_2 \cos\alpha} \implies t_{\min} = \frac{l}{v_2}.$$

**Nhận xét:** Các em có lời giải đúng và gọn gồm Hoàng Mạnh Cường (Quảng Bình), Vũ Duy Hải (Nam Định) và Lê Thành Nam (Hà Nội).

*— OK*

---

## Bài L2/215

**Đề bài:** Cho mạch điện vẽ bên. Cho biết $E_1 = 60\,\text{V}$, $r_1 = 30\,\Omega$; $E_2 = 20\,\text{V}$, $r_2 = 10\,\Omega$; $g = 10\,\Omega$; $R_1 = 18\,\Omega$; $R_2 = 45\,\Omega$; $R_3 = 90\,\Omega$; $R_4 = 6\,\Omega$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-07-l2-215.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/215">
  <figcaption>Hình vẽ Bài L2/215</figcaption>
</figure>

1. $K$ mở, nếu chỉ thay đổi $R_1$ thì cho nó giá trị $R'_1$ nào để công suất tiêu thụ ở $R_1$ đạt giá trị cực đại?
2. Cũng hỏi như vậy với $R_2$.
3. Cũng hỏi như vậy với $R_3$. Tính công suất cực đại $P_{3\max}$ đó.
4. Với mạch điện vẽ bên, thay $R_3$ bằng một vôn kế lí tưởng rồi đóng $K$. Tính số chỉ của vôn kế đó và của điện kế. Tính hiệu suất $H_1$ và $H_2$ của mỗi nguồn điện.

### Hướng dẫn giải

Khi $K$ mở, mạch điện gồm 2 phần độc lập; phần cần nhận xét là nguồn $E_1$ mắc với mạch ngoài gồm $R_1 \parallel R_2 \parallel R_3$. Ở câu 1, với $R_1$ là một ẩn số, tính điện trở mạch ngoài, hiệu điện thế mạch ngoài, từ đó tính $P_1$ và tìm điều kiện để $P_1$ cực đại, rút ra $R'_1 = 15\,\Omega$. Giải tương tự với câu 2 và câu 3, rút ra: $R'_2 = 10\,\Omega$; $R'_3 = 9\,\Omega$ và $P_{3\max} = 9\,\text{W}$.

Với câu 4, thay $R_3$ bằng vôn kế và đóng $K$, vẽ lại mạch điện và áp dụng định luật Ôm cho đoạn mạch, tìm được các phương trình xác định các cường độ dòng điện qua các điện trở (kể cả qua điện kế). Từ đó rút ra $I_g = 0{,}3\,\text{A}$; $U_v = 5{,}4\,\text{V}$. Để tính hiệu suất của nguồn điện, áp dụng công thức $H = \dfrac{U_N}{E}$ với $U_N$ là hiệu điện thế giữa 2 cực của nguồn; rút ra $H_1 = 9\%$ và $H_2 = 15\%$.

**Nhận xét:** Các em có lời giải đúng gồm Nguyễn Xuân Hào (Nam Định), Phạm Quang Hưng (Vĩnh Phú), Nguyễn Hồng Minh (Vĩnh Phú) và Nguyễn Văn Tiến (Đà Nẵng).

*— MT*
