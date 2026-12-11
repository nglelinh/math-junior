---
layout: thtt_article
title: "Lời giải tóm tắt các bài toán thi chọn học sinh giỏi toàn quốc năm 1986"
slug: "06-loi-giai-tom-tat-thi-chon-hsg-toan-quoc-1986"
section: "Thi chọn học sinh giỏi"
author: "Lê Hải Châu"
issue: 155
month: "5–6"
year: 1987
magazine_pages: "12–14"
lang: vi
permalink: /thtt/155/06-loi-giai-tom-tat-thi-chon-hsg-toan-quoc-1986/
---

## Bài 1

*Cho $n$ bất phương trình $4x^2 - 4a_i x + (a_i - 1)^2 \le 0$ với $a_i \in [1/2, 5]$, $i = 1, 2, 3, \dots, n$. Gọi $x_i$ là nghiệm bất kỳ của bất phương trình ứng với tham số $a_i$. Chứng minh rằng:*

$$\sqrt{\frac{\sum\limits_{i=1}^{n} x_i^2}{n}} \le \frac{\sum\limits_{i=1}^{n} x_i}{n} + 1.$$

**Lời giải:** Ta có $\Delta'_i = (2a_i)^2 - 4(a_i^2 - 2a_i + 1) = 4(2a_i - 1) \ge 0$ do $a_i \ge 1/2$ nên các bất phương trình có nghiệm

$$\frac{2a_i - \sqrt{4(2a_i - 1)}}{4} \le x_i \le \frac{2a_i + \sqrt{4(2a_i - 1)}}{4}$$

hay

$$\frac{a_i - \sqrt{2a_i - 1}}{2} \le x_i \le \frac{a_i + \sqrt{2a_i - 1}}{2}. \tag{1}$$

Từ $(a_i - 1)^2 \ge 0$ suy ra $a_i^2 \ge 2a_i - 1$. Do $2a_i - 1 \ge 0$ nên có $a_i - \sqrt{2a_i - 1} \ge 0$. Mặt khác do $a_i \le 5$ nên

$$\frac{a_i + \sqrt{2a_i - 1}}{2} \le \frac{5 + 3}{2} = 4.$$

Vậy từ hệ thức $(1)$ ta có $0 \le x_i \le 4$.

Theo định lý đảo của tam thức bậc hai, ta có:

$$x_i^2 - 4x_i \le 0 \quad (i = \overline{1, n}) \Rightarrow \sum_{i=1}^{n} x_i^2 - 4\sum_{i=1}^{n} x_i \le 0 \Rightarrow \frac{\sum\limits_{i=1}^{n} x_i^2}{n} \le \frac{4\sum\limits_{i=1}^{n} x_i}{n}. \tag{2}$$

Ta lại có:

$$\left[\frac{\sum\limits_{i=1}^{n} x_i}{n} - 1\right]^2 \ge 0 \Rightarrow \left[\frac{\sum\limits_{i=1}^{n} x_i}{n} + 1\right]^2 \ge \frac{4\sum\limits_{i=1}^{n} x_i}{n}. \tag{3}$$

Từ $(2)$ và $(3)$ ta có bất đẳng thức cần chứng minh.

## Bài 2

*Gọi $R$ và $r$ là bán kính các hình cầu ngoại tiếp và nội tiếp hình chóp $1986$-giác đều.*

1. *Chứng minh rằng $\dfrac{R}{r} \ge 1 + \dfrac{1}{\cos(\pi/1986)}$.*
2. *Tính diện tích xung quanh của hình chóp có cạnh đáy bằng $a$ khi ở bất đẳng thức trên xảy ra dấu bằng.*

**Lời giải:** Ta xét bài toán với hình chóp $n$-giác đều. Khi $n = 1986$ ta trở về bài toán phải giải.

Do hình chóp đã cho là đều nên các tâm $O$ và $I$ của hình cầu ngoại tiếp và nội tiếp nằm trên đường cao $SH$ của hình chóp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-12-hsg-1986-bai-2.svg' | relative_url }}" alt="Hình vẽ Bài 2: Hình chóp n-giác đều với tâm mặt cầu ngoại tiếp O và nội tiếp I">
</figure>

Ta có

$$r = HI = HF \cdot \operatorname{tg}\widehat{IFH} = \frac{a}{2}\operatorname{cotg}\frac{\pi}{n}\,\operatorname{tg}\frac{\alpha}{2} \tag{1}$$

với $\widehat{SFH} = \alpha$ và $IF$ là phân giác góc $\widehat{HFS}$.

Ta lại có:

$$SH = HA_3 \cdot \operatorname{tg}\widehat{SA_3H} = \frac{a\operatorname{tg}\varphi}{2\sin(\pi/n)}$$

($HA_3$ là bán kính đường tròn ngoại tiếp $n$-giác đều) và khi $O$ nằm trong hình chóp thì:

$$SH = SO + OH = R + \sqrt{OA_3^2 - HA_3^2} = R + \sqrt{R^2 - \frac{a^2}{4\sin^2(\pi/n)}}.$$

Vậy ta có:

$$R + \sqrt{R^2 - \frac{a^2}{4\sin^2(\pi/n)}} = \frac{a\operatorname{tg}\varphi}{2\sin(\pi/n)}.$$

Từ đó rút ra được:

$$R = \frac{a}{2\sin(\pi/n)\sin 2\varphi}.$$

Vậy theo $(1)$ ta có:

$$\frac{R}{r} = \frac{1}{\cos(\pi/n)\sin 2\varphi\,\operatorname{tg}(\alpha/2)}. \tag{2}$$

Từ đó ta chứng minh được

$$\frac{R}{r} \ge 1 + \frac{1}{\cos(\pi/n)}. \tag{3}$$

Khi $O$ nằm ngoài hình chóp thì $SH = SO - OH$, ta cũng được kết quả như trên.

Diện tích xung quanh:

$$S_{\text{xq}} = n \cdot S_{SA_2A_3} = \frac{n}{2} \cdot SF \cdot A_2A_3 = \frac{n}{2}\cdot a \cdot \frac{HF}{\cos\alpha} = \frac{na}{2\cos\alpha}\cdot \frac{a}{2}\operatorname{cotg}\frac{\pi}{n} = \frac{na^2\operatorname{cotg}(\pi/n)}{4\cos\alpha}.$$

Sử dụng đẳng thức trong $(3)$ và sau một số biến đổi ta được:

$$S_{\text{xq}} = \frac{na^2\left(\cos(\pi/n) + 1\right)}{4\sin(\pi/n)}.$$

## Bài 3

*Cho $M(y)$ là một đa thức bậc $n$ sao cho $M(y) = 2^y$ với $y = 1, 2, 3, \dots, n + 1$. Tìm $M(n + 2)$.*

**Lời giải:** Nhận xét rằng:

$$2^m = (1 + 1)^m = C_m^0 + C_m^1 + \dots + C_m^m$$

với $m$ nguyên dương, trong đó $C_m^k = \dfrac{m(m - 1)(m - 2)\dots(m - k + 1)}{k!}$.

Xét đa thức bậc $n$:

$$P(y) = 2\sum_{k=0}^{n} \frac{(y - 1)(y - 2)\dots(y - k)}{k!}$$

(với quy ước số hạng ứng với $k = 0$ bằng $1$). Với $y = 1, 2, \dots, n + 1$ ta có

$$P(y) = 2\left(C_{y-1}^0 + C_{y-1}^1 + \dots + C_{y-1}^{y-1}\right) = 2^y.$$

Như vậy hai đa thức bậc $n$ là $M(y)$ và $P(y)$ trùng nhau tại $n + 1$ giá trị phân biệt nên $P(y) \equiv M(y)$ và ta có:

$$M(n + 2) = 2\left(C_{n+1}^0 + C_{n+1}^1 + \dots + C_{n+1}^n\right) = 2\left(2^{n+1} - C_{n+1}^{n+1}\right) = 2^{n+2} - 2.$$

## Bài 4

*Cho hình vuông $ABCD$ cạnh $2a$. Trong mặt phẳng vuông góc với mặt phẳng $(ABCD)$ qua $AB$ ta dựng tam giác đều $AMB$. Một điểm $S$ chạy trên $AB$ cách $B$ một khoảng $SB = x$. Gọi $P$ là hình chiếu của $M$ trên $SC$ và $E, O$ theo thứ tự là các điểm giữa của $AB, CM$.*

1. *Tìm quỹ tích của $P$ khi $S$ chạy trên $AB$.*
2. *Tính các giá trị cực đại và cực tiểu của $SO$.*

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/155/figures/fig-13-hsg-1986-bai-4.svg' | relative_url }}" alt="Hình vẽ Bài 4: Hình vuông ABCD và tam giác đều AMB vuông góc mặt phẳng đáy">
</figure>

1) Theo định lý ba đường vuông góc thì $EP \perp CS$ ($ME \perp \text{mp}(ABCD)$), tức là $\widehat{EPC} = 90^\circ$. Vậy quỹ tích của $P$ là cung tròn đường kính $EC$ giới hạn ở hai đầu $B$ và $I$ ($I$ là hình chiếu của $M$ trên $AC$).

2) $SO$ là trung tuyến của tam giác $MSC$ nên

$$SO^2 = \frac{2(SM^2 + SC^2) - MC^2}{4}.$$

Nhưng $MS^2 = x^2 + 4a^2 - 4ax\cos 60^\circ = x^2 + 4a^2 - 2ax$; $SC^2 = 4a^2 + x^2$; $MC^2 = 8a^2$.

Vậy $SO$ cực đại khi $x = 2a$, lúc đó giá trị cực đại bằng $2a$. $SO$ cực tiểu khi $x = a/2$, lúc đó giá trị cực tiểu bằng $\dfrac{a\sqrt{7}}{2}$.

## Bài 5

*Tìm các giá trị tự nhiên của $n$ ($n > 1$) để cho bất đẳng thức*

$$\sum_{i=1}^{n} x_i^2 \ge x_n \sum_{i=1}^{n-1} x_i$$

*đúng với mọi $x_i$ ($i = 1, 2, 3, \dots, n$).*

**Lời giải:** Với $x_1 = x_2 = \dots = x_{n-1} = 1$ và $x_n = 2$, bất đẳng thức cho ta:

$$n - 1 + 4 \ge (n - 1) \cdot 2.$$

Suy ra $n \le 5$. Ta viết bất đẳng thức đã cho như sau:

$$x_n^2 - (x_1 + \dots + x_{n-1})x_n + (x_1^2 + \dots + x_{n-1}^2) \ge 0.$$

Vế trái là một tam thức bậc hai đối với $x_n$. Tam thức này không âm với mọi $x_n$ khi và chỉ khi biệt số

$$\Delta = (x_1 + \dots + x_{n-1})^2 - 4(x_1^2 + \dots + x_{n-1}^2) \le 0$$

hay

$$4(x_1^2 + \dots + x_{n-1}^2) \ge (x_1 + \dots + x_{n-1})^2. \tag{1}$$

Áp dụng bất đẳng thức Côsi – Bunhiacôpxki cho $x_1, x_2, \dots, x_{n-1}$ bất kỳ và $1, 1, \dots, 1$ ($n - 1$ lần) ta có:

$$(n - 1)(x_1^2 + \dots + x_{n-1}^2) \ge (x_1 + \dots + x_{n-1})^2. \tag{2}$$

Với $4 \ge n - 1$, từ $(2)$ ta thấy bất đẳng thức $(1)$ luôn xảy ra với mọi $x_1, x_2, \dots, x_{n-1}$.

Vậy các giá trị tự nhiên của $n$ thỏa mãn đầu bài là $n = 2, 3, 4, 5$.

## Bài 6

*Từ dãy số tự nhiên $1, 2, 3, \dots$, ta lập dãy số sau: Số hạng thứ nhất là số lẻ, cụ thể là số $1$; Hai số hạng tiếp theo là các số chẵn $2$ và $4$; Ba số hạng tiếp theo là các số lẻ $5, 7, 9$; Bốn số hạng tiếp theo là các số chẵn $10, 12, 14, 16$; Năm số hạng tiếp theo là các số lẻ $17, 19, 21, 23, 25$. Tìm số hạng thứ $n$ của dãy số trên.*

**Lời giải:** Ta so sánh dãy số $A$ đã cho với dãy số $B = \{2n\}$ và gọi $H = \{h_n\}$ là dãy số gồm hiệu những số hạng tương ứng của $B$ và $A$:

| Dãy | Nhóm 1 | Nhóm 2 | Nhóm 3 | Nhóm 4 | Nhóm 5 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $B = \{2n\}$ | $2$ | $4,\ 6$ | $8,\ 10,\ 12$ | $14,\ 16,\ 18,\ 20$ | $22,\dots$ |
| $A = \{a_n\}$ | $1$ | $2,\ 4$ | $5,\ 7,\ 9$ | $10,\ 12,\ 14,\ 16$ | $17,\dots$ |
| $H = \{h_n\}$ | $1$ | $2,\ 2$ | $3,\ 3,\ 3$ | $4,\ 4,\ 4,\ 4$ | $5,\dots$ |

Theo bảng trên ta thấy rằng $H$ gồm một số $1$, hai số $2$, ba số $3$,..., $n$ số $n$ và $a_n = 2n - h_n$.

Ta hãy tìm $h_n$. Các số hạng của $H$ gồm những nhóm có giá trị lặp lại:

$$(1),\ (2, 2),\ (3, 3, 3),\dots,\ \underbrace{(k-1, k-1, \dots)}_{k-1 \text{ lần}},\ \underbrace{(k, k, \dots)}_{k \text{ lần}},\dots$$

Ta phải tìm nhóm có $h_n$, nếu $h_n$ ở trong nhóm thứ $k$ thì giá trị của nó là $k$. Ta thấy rằng phần của dãy trước nhóm $k$ là: một số $1$, hai số $2$,..., $k - 1$ số $k - 1$, với $1 + 2 + 3 + \dots + (k - 1) = \dfrac{(k - 1)k}{2}$ số hạng.

Như vậy, nếu $\dfrac{(k - 1)k}{2} + 1 \le n < \dfrac{k(k + 1)}{2} + 1$ thì $h_n = k$. Ta giải hệ bất phương trình trên để tìm $k$ theo $n$, nghĩa là tính $h_n$ theo $n$:

a) $\dfrac{(k - 1)k}{2} + 1 \le n \Leftrightarrow \dfrac{1 - \sqrt{8n - 7}}{2} \le k \le \dfrac{1 + \sqrt{8n - 7}}{2}$.

b) $\dfrac{k(k + 1)}{2} + 1 > n \Leftrightarrow k < \dfrac{-1 - \sqrt{8n - 7}}{2}$ hoặc $k > \dfrac{-1 + \sqrt{8n - 7}}{2}$.

Như vậy:

$$\frac{-1 + \sqrt{8n - 7}}{2} < k \le \frac{1 + \sqrt{8n - 7}}{2}.$$

Suy ra $k = \left[\dfrac{1 + \sqrt{8n - 7}}{2}\right] = h_n$ (dấu $[x]$ chỉ phần nguyên của $x$).

Vậy:

$$a_n = 2n - \left[\frac{1 + \sqrt{8n - 7}}{2}\right], \qquad n = 1, 2, \dots$$

**Nhận xét:** Qua việc chấm các bài thi năm nay chúng tôi thấy một số bài làm còn bộc lộ một số thiếu sót cần khắc phục:

1. *Xét sót trường hợp.* Chẳng hạn: Khi giải bài số 2, có nhiều bài giải không xét trường hợp tâm $O$ mặt cầu ngoại tiếp nằm ngoài hình chóp.
2. *Không xét phần giới hạn cho quỹ tích.* Thí dụ như ở bài 4, nhiều bài không giới hạn quỹ tích nên dẫn đến lúng túng và sai lầm trong phần đảo.
3. *Sử dụng công thức không thuộc phạm vi của chương trình toán phổ thông và phổ thông chuyên toán mà không chứng minh.* Chẳng hạn khi giải bài 3 một số bài giải đã sử dụng công thức La-grăng (Lagrange) mà không chứng minh.
