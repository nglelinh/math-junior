---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/229 – T10/229 và L1/229 – L2/229)"
slug: "02-giai-bai-ky-truoc-229"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 233
month: "11"
year: 1996
magazine_pages: "2–7"
pages: "2–7"
lang: vi
permalink: /thtt/233/02-giai-bai-ky-truoc-229/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 233">
</figure>

## Bài T1/229

**Đề bài.** Cho $x > 0, y > 0, z > 0$. Chứng minh:
$$(xyz + 1)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) + \frac{x}{z} + \frac{z}{y} + \frac{y}{x} \ge x + y + z + 6.$$
Đẳng thức xảy ra khi nào?

**Lời giải** *(của bạn Nguyễn Hoạch Trúc Sinh, 8A, Quốc học Quy Nhơn)*.

Ta có vế trái là:
$$A = \left(yz + \frac{z}{y}\right) + \left(xy + \frac{y}{x}\right) + \left(xz + \frac{x}{z}\right) + \frac{1}{x} + \frac{1}{y} + \frac{1}{z}.$$

Áp dụng bất đẳng thức Côsi ta có:
$$yz + \frac{z}{y} \ge 2z, \qquad xy + \frac{y}{x} \ge 2y, \qquad xz + \frac{x}{z} \ge 2x.$$

Vậy:
$$A \ge 2x + 2y + 2z + \frac{1}{x} + \frac{1}{y} + \frac{1}{z} = x + y + z + \left(x + \frac{1}{x}\right) + \left(y + \frac{1}{y}\right) + \left(z + \frac{1}{z}\right) \ge x + y + z + 6.$$

Dấu bằng xảy ra khi và chỉ khi $xy = \dfrac{y}{x}$, $xz = \dfrac{x}{z}$, $yz = \dfrac{z}{y}$, $x = \dfrac{1}{x}$, $y = \dfrac{1}{y}$, $z = \dfrac{1}{z}$. Điều này tương đương với $x = y = z = 1$.

**Nhận xét.** Bài toán này được hàng trăm bạn gửi lời giải đến; tuyệt đại đa số giải đúng, ngắn gọn như trên (tiêu biểu có Đinh Nam Dương – Nghệ An, Lê Anh Thơ – Thanh Hóa, Đỗ Thùy Chi – Hải Phòng, Lê Anh Vinh – Hà Nội, Lê Trung Kiên – Huế và nhiều bạn khác).

Bạn **Đỗ Ngọc Đức** (6H Trưng Vương, Hà Nội) đã phát biểu và chứng minh bài toán tổng quát sau: Cho $n \ge 3$ và $a_1, \dots, a_n > 0$. Chứng minh rằng:
$$(a_1 \cdots a_n + 1)\left(\frac{1}{a_1} + \cdots + \frac{1}{a_n}\right) + \frac{a_2}{a_3 \cdots a_n} + \frac{a_3}{a_4 \cdots a_n a_1} + \cdots + \frac{a_n}{a_1 \cdots a_{n-2}} + \frac{a_1}{a_2 \cdots a_{n-1}} \ge a_1 + \cdots + a_n + 2n.$$

*Đặng Hùng Thắng*

---

## Bài T2/229

**Đề bài.** Tìm nghiệm nguyên của phương trình:
$$x^2 + x^3 + x^4 + x^5 = 271440.$$

**Lời giải** *(của Nguyễn Hải Hà, 9b, Chuyên Văn – Toán Ứng Hòa, Hà Tây)*.

$$x^2 + x^3 + x^4 + x^5 = 271440 \iff x^2(x^2 + 1)(x + 1) = 2^4 \cdot 3^2 \cdot 5 \cdot 13 \cdot 29. \tag{1}$$

Từ (1) ta suy ra ngay nghiệm $x$ phải lớn hơn $1$ và $x^2$ là ước chính phương của $271440$. Các ước chính phương của $271440$ có thể là $2^2, 2^4, 2^2 \cdot 3^2, 2^4 \cdot 3^2$. Xét ước chính phương lớn nhất $2^4 \cdot 3^2 = (2^2 \cdot 3)^2 = 12^2$.

Thay $x^2 = 12^2$ vào phương trình ta thấy phương trình được nghiệm đúng:
$$x^2(x^2 + 1)(x + 1) = 12^2(12^2 + 1)(12 + 1) = 271440.$$

Với $x^2 = (2 \cdot 3)^2 = 6^2$ (và các ước nhỏ hơn) ta thấy:
$$6^2(6^2 + 1)(6 + 1) < 12^2(12^2 + 1)(12 + 1) = 271440.$$

Vậy $x = 12$ là nghiệm duy nhất.

**Nhận xét.** Hầu hết các lời giải gửi đến đều đúng, song một số lập luận còn dài dòng. Các bạn có lời giải tốt đến từ Hà Bắc, Lào Cai, Vĩnh Phú, Hà Tây, Hà Nội, Quảng Ninh, Hải Phòng, Thanh Hóa, Khánh Hòa, TP Hồ Chí Minh (như Nguyễn Danh Nam, Nguyễn Hồng Quang, Đỗ Thùy Chi, Nguyễn Cẩm Thạch...).

*Tố Nguyên*

---

## Bài T3/229

**Đề bài.** Giải phương trình:
$$(x^2 - 3x + 2)(x^2 + 15x + 56) + 8 = 0.$$

**Lời giải.** Ta có:
$$\begin{aligned}
(x^2 - 3x + 2)(x^2 + 15x + 56) + 8
&= x^4 + 12x^3 + 13x^2 - 138x + 120 \\
&= (x^4 + 6x^3 - 15x^2) + (6x^3 + 36x^2 - 90x) - (8x^2 + 48x - 120) \\
&= x^2(x^2 + 6x - 15) + 6x(x^2 + 6x - 15) - 8(x^2 + 6x - 15) \\
&= (x^2 + 6x - 15)(x^2 + 6x - 8) \\
&= (x + 3 - 2\sqrt{6})(x + 3 + 2\sqrt{6})(x + 3 + \sqrt{17})(x + 3 - \sqrt{17}) = 0.
\end{aligned}$$

Vậy phương trình có $4$ nghiệm là:
$$x_1 = -3 + 2\sqrt{6}; \quad x_2 = -3 - 2\sqrt{6}; \quad x_3 = -3 + \sqrt{17}; \quad x_4 = -3 - \sqrt{17}.$$

**Nhận xét.** Có $241$ bài giải trong đó có $8$ bài giải sai. Nhiều bạn có lời giải tốt đến từ Lâm Đồng, Khánh Hòa, Vĩnh Long, Lào Cai, Hà Nội, Thanh Hóa, Vĩnh Phú, Vũng Tàu, Tuyên Quang, Yên Bái, Cao Bằng (như Phạm Nguyên Thắng, Hán Minh Trung, Nguyễn Cảnh Toàn...).

*Đặng Viễn*

---

## Bài T4/229

**Đề bài.** Cho tam giác $ABC$ với các cạnh $a = 5$; $b = 6$; $c = 7$. Tính khoảng cách giữa tâm đường tròn nội tiếp và trọng tâm của tam giác đó.

**Lời giải.** Gọi $M$ là trung điểm của $AC$ và $G$ là trọng tâm tam giác $ABC$, ta có $G$ nằm trên đoạn $BM$ sao cho:
$$GM : GB = 1 : 2 \quad \text{(hay } BG : BM = 2 : 3\text{)}. \tag{1}$$

Gọi $O$ là tâm đường tròn nội tiếp tam giác $ABC$ và $I$ là giao điểm của $AC$ với tia $BO$. $AO, BO$ là các phân giác của các góc tương ứng $BAC, ABC$. Áp dụng định lí về tính chất đường phân giác (hình học 8), ta có:
$$\frac{IA}{IC} = \frac{BA}{BC} = \frac{7}{5} \Rightarrow \frac{IA}{AC} = \frac{IA}{IA + IC} = \frac{7}{5 + 7} = \frac{7}{12}.$$

Vậy $IA = 7AC : 12 = 3{,}5$. Với phân giác $AO$, ta lại có:
$$\frac{OI}{OB} = \frac{AI}{AB} = \frac{3{,}5}{7} = \frac{1}{2}. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-02-t4-229.svg' | relative_url }}" alt="Hình vẽ Bài T4/229 — Khoảng cách giữa tâm nội tiếp O và trọng tâm G">
  <figcaption>Hình vẽ Bài T4/229</figcaption>
</figure>

Kết hợp (1) với (2), ta có $GO \parallel IM$ (định lí Talét đảo). Vậy:
$$\frac{OG}{IM} = \frac{BG}{BM} = \frac{2}{3}, \quad \text{hay } OG = \frac{2}{3}IM = \frac{2}{3}(IA - AM) = \frac{2}{3}(3{,}5 - 3) = \frac{1}{3}.$$

Khoảng cách cần tìm là $\dfrac{1}{3}$.

**Nhận xét.** Có $96$ bài giải trong đó có $5$ bài giải sai. Nhiều bài trình bày dài dòng, có bài trình bày hết bốn trang giấy (!). Đặc biệt có bạn Hán Minh Trung (lớp 6E THCS Năng khiếu TP Thanh Hóa) cùng nhiều bạn khác ở Hà Nội, Thanh Hóa, Vĩnh Phú, Tiền Giang, Huế, Bình Định, Quảng Ngãi, Bắc Thái, TP Hồ Chí Minh có lời giải tốt.

*Đặng Viễn*

---

## Bài T5/229

**Đề bài.** Trên mặt phẳng cho góc $xOy$ cố định ($\widehat{xOy} = 60^\circ$). Một tam giác cân $MAB$ ($MA = MB = a$ không đổi; $\widehat{AMB} = 120^\circ$) thay đổi vị trí sao cho hai đỉnh $A, B$ chạy trên các tia tương ứng $Ox, Oy$. Tìm quỹ tích của điểm $M$.

**Lời giải vắn tắt.** Gọi $M_1$ là tâm vòng tròn ngoại tiếp $\triangle OAB$, $M_2$ là trung điểm của cung nhỏ $AB$ của đường tròn đó. Để tìm tập $M$ ta cần tìm tập $\{M_1\} \cup \{M_2\}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-02-t5-229a.svg' | relative_url }}" alt="Hình vẽ Bài T5/229 — Hai vị trí M1 và M2 của điểm M">
  <figcaption>Hai vị trí $M_1, M_2$ tương ứng với đường tròn ngoại tiếp $\triangle OAB$</figcaption>
</figure>

a) **Tập $\{M_1\}$:**
Ta có $OM_1 = M_1A = BM_1 = a$, và $\widehat{M_1OA} \le 90^\circ$, $\widehat{M_1OB} \le 90^\circ$.
Suy ra $M_1$ thuộc cung nhỏ $\widehat{M'M''}$ của đường tròn $(O, a)$ (ở đây $OM' \perp Oy$, $OM'' \perp Ox$; $OM'$ khác phía với $Oy$ so với $Ox$; $OM''$ khác phía với $Ox$ so với $Oy$).

b) **Tập $\{M_2\}$:** Là đoạn $M_1M_2$ trong đó $M_1, M_2$ thuộc phân giác $Oz$ của góc $xOy$, $OM_1 = a$, $OM_2 = 2a$.

Vậy tập các điểm $M$ chính là $\widehat{M'M''} \cup M_1M_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-02-t5-229b.svg' | relative_url }}" alt="Hình vẽ Bài T5/229 — Quỹ tích gồm cung tròn M'M'' và đoạn thẳng M1M2">
  <figcaption>Quỹ tích của điểm $M$: cung nhỏ $\widehat{M'M''}$ hợp với đoạn $M_1M_2$</figcaption>
</figure>

**Nhận xét.** Một số bạn chỉ tìm được $1$ trong $2$ tập $M_1$ hoặc $M_2$. Nhiều bạn có lời giải tốt đến từ Vĩnh Phú, Hà Tây, Hà Nội, Thanh Hóa, Quảng Bình, Quảng Trị, Quảng Ngãi, Khánh Hòa, TP Hồ Chí Minh.

*Vũ Kim Thủy*

---

## Bài T6/229

**Đề bài.** Cho dãy số $\{x_n\}$ thỏa mãn $1 < x_1 < 2$ và $x_{n+1} = 1 + x_n - \dfrac{x_n^2}{2}$ với mọi $n \ge 1$. Chứng minh rằng dãy $\{x_n\}$ hội tụ và tìm giới hạn của nó.

**Lời giải.**

**Cách 1** *(của bạn Nguyễn Minh Phương, 10A Hùng Vương, Phú Thọ)*.

Ta có:
$$x_{n+1} = \frac{3 - (x_n - 1)^2}{2}.$$

Từ đó bằng quy nạp dễ thấy $1 < x_n < 2$ với mọi $n \ge 1$. Khi đó:
$$|x_{n+1} - \sqrt{2}| = \frac{1}{2}\left|(3 - (x_n - 1)^2) - (3 - (\sqrt{2} - 1)^2)\right| = \frac{1}{2}|x_n - \sqrt{2}|\cdot|\sqrt{2} - (2 - x_n)|. \tag{1}$$

Vì $0 < 2 - x_n < \sqrt{2}$ (và $0 < x_n - 1 < 1$, nên $|2 - x_n - \sqrt{2}| < \sqrt{2}$) do đó từ (1) suy ra:
$$|x_{n+1} - \sqrt{2}| < \frac{1}{2}|x_n - \sqrt{2}|\sqrt{2} = \frac{1}{\sqrt{2}}|x_n - \sqrt{2}|.$$

Suy ra:
$$|x_n - \sqrt{2}| < \left(\frac{1}{\sqrt{2}}\right)^{n-1}|x_1 - \sqrt{2}|.$$

Vì $\lim \left(\dfrac{1}{\sqrt{2}}\right)^{n-1} = 0$ nên suy ra $\lim x_n = \sqrt{2}$.

**Cách 2** *(của bạn Nguyễn Ngọc Hưng, 12T Thanh Hóa)*.

Bằng quy nạp dễ thấy $1 < x_n < 2$. Xét hàm số $f(x) = 1 + x - \dfrac{x^2}{2}$ có $f'(x) = 1 - x < 0$ với mọi $x \in (1, 2)$, vậy $f(x)$ nghịch biến trong $(1, 2)$. Do đó:

a) Nếu $x_1 \ge x_3$ thì $f(x_1) \le f(x_3) \Rightarrow x_2 \le x_4$; tiếp tục như vậy ta có $x_1 \ge x_3 \ge x_5 \ge \cdots$ và $x_2 \le x_4 \le \cdots$. Thành thử hai dãy $\{x_{2k}\}$ và $\{x_{2k+1}\}$ hội tụ và giả sử $a = \lim x_{2k}$, $b = \lim x_{2k+1}$. Qua giới hạn ta có:
$$a = 1 + b - \frac{b^2}{2}, \qquad b = 1 + a - \frac{a^2}{2} \iff (a - b)(a + b - 4) = 0.$$

Chú ý rằng $x_n < \dfrac{3}{2}$ với mọi $n \ge 2$ do đó $a + b \le \dfrac{6}{2} = 3$. Suy ra rằng $a = b$. Vậy $\lim x_n$ tồn tại.

b) Tương tự nếu $x_1 \le x_3$ ta cũng có $\lim x_n$ tồn tại. Gọi giới hạn là $A$. Ta có $A = 1 + A - \dfrac{A^2}{2} \Rightarrow A = \sqrt{2}$.

**Nhận xét.** Nhiều bạn có lời giải tốt (như Nguyễn Tiến Dũng – Đà Nẵng, Trần Nam Dũng – Nghệ An, Đặng Hữu Thọ – Bình Định, Đào Ngọc Luân – Hà Nội...). Có khá nhiều lời giải sai, khẳng định dãy $\{x_n\}$ là tăng và bị chặn hoặc chứng minh giới hạn là $\dfrac{3}{2}$.

*Đặng Hùng Thắng*

---

## Bài T7/229

**Đề bài.** Cho hàm số $f(x)$ liên tục trên $[0, 1]$, có đạo hàm trong $(0, 1)$ và $f(0) = f(1) = 0$. Chứng minh rằng tồn tại một số $c \in (0, 1)$ sao cho $f(c) = 1996 f'(c)$. Hỏi kết luận của bài toán có thay đổi không nếu $f(0) = f(1) = m$, với $m$ là số thực khác $0$ cho trước?

**Lời giải** *(của Lê Quang Nẫm, Cao Thế Anh, Trương Vinh Lân, Nguyễn Ngọc Phúc, Trần Tiến Dũng, Trịnh Hữu Trung, Nguyễn Tiến Dũng, Phan Anh Huy)*.

Xét hàm số $g(x) = e^{\frac{-x}{1996}} f(x)$ xác định trên $[0, 1]$. Từ các giả thiết đối với hàm $f(x)$ suy ra hàm $g(x)$ liên tục trên $[0, 1]$, có đạo hàm trong $(0, 1)$ và $g(0) = g(1) = 0$. Bởi thế, theo định lí Lagrăng (hay định lí Rôn), ta có: $\exists c \in (0, 1)$ sao cho $g'(c) = 0$ (1).

Mà $g'(x) = e^{\frac{-x}{1996}}\left[f'(x) - \dfrac{1}{1996}f(x)\right]$ với mọi $x \in (0, 1)$, và $e^{\frac{-x}{1996}} \ne 0$ với mọi $x \in (0, 1)$ nên từ (1) ta có:
$$f'(c) - \frac{1}{1996}f(c) = 0 \quad \text{hay } f(c) = 1996 f'(c). \quad \text{(Đpcm)}$$

Khi thay điều kiện $f(0) = f(1) = 0$ bởi điều kiện $f(0) = f(1) = m$ ($m \ne 0$ cho trước) thì kết luận của bài toán sẽ không còn đúng với $f(x)$ là hàm bất kì thỏa mãn điều kiện $f(x)$ liên tục trên $[0, 1]$ và có đạo hàm trong $(0, 1)$. Chẳng hạn, xét hàm $f(x) \equiv m$ với mọi $x \in [0, 1]$. Lúc này, dễ thấy ta sẽ có $f(c) \ne 1996 f'(c)$ với mọi $c \in (0, 1)$.

**Nhận xét.** Nhiều bạn tỏ ra không nắm vững các tính chất của đạo hàm và hiểu chưa đúng về định lí Lagrăng, dẫn tới giải sai hoặc chỉ giải đúng phần đầu. Ngoài các bạn nêu trên còn có Phan Thanh Hải (Lâm Đồng), Trần Đức Thuận (Quảng Bình), Lê Văn Cường (Thanh Hóa), Nguyễn Anh Hoa (Nam Hà), Lê Tuấn Anh (Hà Nội) có lời giải tốt.

*Nguyễn Khắc Minh*

---

## Bài T8/229

**Đề bài.** Tìm tất cả các số thực $a > 2$ sao cho:
$$\int_0^1 \frac{(1 - t^2)\,dt}{t^4 + at^2 + 1} = \frac{\pi}{8}. \tag{1}$$

**Giải** *(của đa số các bạn)*.

Đặt $x = \dfrac{2t}{1 + t^2}$ thì $dx = \dfrac{2(1 - t^2)\,dt}{(1 + t^2)^2}$ và:
$$\int_0^1 \frac{(1 - t^2)\,dt}{t^4 + at^2 + 1} = \frac{1}{2}\int_0^1 \frac{dx}{1 + \dfrac{a - 2}{4}x^2} = \frac{1}{\sqrt{a - 2}}\operatorname{arctg}\frac{\sqrt{a - 2}}{2}.$$

Suy ra:
$$(1) \iff \operatorname{arctg} u = \frac{\pi}{4} u, \tag{2}$$
với $u = \dfrac{\sqrt{a - 2}}{2} > 0$.

Xét hàm số $f(u) = \operatorname{arctg} u - \dfrac{\pi}{4}u$, $u > 0$. Ta có:
$$f'(u) = \frac{1}{1 + u^2} - \frac{\pi}{4}; \qquad f'(u) = 0 \iff u = \sqrt{\frac{4}{\pi} - 1}.$$

| $u$ | $0$ | | $\sqrt{\dfrac{4}{\pi} - 1}$ | | $1$ | | $+\infty$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(u)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $f(u)$ | $0$ | $\nearrow$ | cực đại | $\searrow$ | $0$ | $\searrow$ | $-\infty$ |

Vậy phương trình (2) có nghiệm duy nhất $u = 1$, hay $\dfrac{\sqrt{a - 2}}{2} = 1 \iff a = 6$.

**Nhận xét.** Bài này thực chất là bài T8/227. Các bạn gửi bài giải đến đều cho đáp số đúng; có nhiều bạn có cách giải khác ngắn gọn hơn, song phải sử dụng đến tích phân trên khoảng vô hạn.

*Nguyễn Văn Mậu*

---

## Bài T9/229

**Đề bài.** Gọi $AA_1, BB_1$ là hai đường cao của tam giác nhọn $ABC$, $M$ và $M_1$ lần lượt là trung điểm của các đoạn thẳng $AB$ và $A_1B_1$. Đường thẳng $CM$ cắt lại đường tròn $(A_1B_1C)$ ở $T$ và đường thẳng $CM_1$ cắt lại đường tròn $(ABC)$ ở $T_1$. Chứng minh rằng $T_1$ đối xứng với $T$ qua đường thẳng $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-02-t9-229.svg' | relative_url }}" alt="Hình vẽ Bài T9/229 — Tam giác ABC, đường tròn (ABC) và (A1B1C)">
  <figcaption>Hình vẽ Bài T9/229</figcaption>
</figure>

**Lời giải 1** *(Dựa theo lời giải của Trần Tấn Đạt, 8A1 Chu Văn An, Hà Nội)*.

Vì $A_1$ và $B_1$ nằm trên đường tròn đường kính $AB$, tâm $M$, nên ta được:
$$\widehat{CA_1B_1} = \widehat{AB_1M} \quad \text{(chính xác là } \widehat{CA_1B_1} = \widehat{CAB}\text{)} \tag{1}$$
và do đó:
$$\triangle A_1B_1C \sim^* \triangle ABC. \tag{2}$$
*(Kí hiệu $\sim^*$ chỉ rằng hai tam giác này đồng dạng nghịch, tức đồng dạng nhưng ngược hướng.)*

Lại vì $T$ nằm trên đường tròn $v_1(A_1B_1C)$, nên có:
$$\widehat{CA_1B_1} = \widehat{CTB_1}. \tag{3}$$

Từ (1) và (3) suy ra:
- $\widehat{MAB_1} = \widehat{CTB_1}$ và do đó $A, M, T, B_1$ cùng thuộc một đường tròn; từ đó:
$$\widehat{MAT} = \widehat{MB_1T}, \quad \text{hay là } \widehat{BAT} = \widehat{MB_1T}. \tag{4}$$
- Đường thẳng $MB_1$ là tiếp tuyến tại $B_1$ của đường tròn $v_1(A_1B_1C)$ và do đó:
$$\widehat{MB_1T} = \widehat{B_1CT}, \quad \text{hay là } \widehat{MB_1T} = \widehat{ACM}. \tag{5}$$

Từ (2) suy ra $\triangle CA_1M_1 \sim^* \triangle CAM$ và do đó:
$$\widehat{ACM} = \widehat{M_1CA_1} = \widehat{T_1CB}. \tag{6}$$

Cuối cùng, vì $T_1$ nằm trên đường tròn $v(ABC)$, nên ta được:
$$\widehat{T_1CB} = \widehat{T_1AB}. \tag{7}$$

Từ (4), (5), (6) và (7) suy ra:
$$\widehat{BAT} = \widehat{T_1AB}. \tag{8}$$

Chứng minh tương tự, ta được:
$$\widehat{TBA} = \widehat{ABT_1}. \tag{9}$$

Từ (8) và (9) suy ra $\triangle ABT_1 =^* \triangle ABT$ (bằng nhau ngược hướng) và do đó $T_1$ và $T$ đối xứng với nhau qua đường thẳng $AB$ (đ.p.c.m.).

**Lời giải 2** *(Dựa theo Trần Nam Dũng, 11CT, Phan Bội Châu, Nghệ An và một số bạn khác)*.

Gọi $T_2$ là giao điểm thứ hai của đường thẳng $CM$ với đường tròn $v(ABC)$. Cũng chứng minh như trên, vì $CM$ và $CM_1$ là hai trung tuyến tương ứng của hai tam giác đồng dạng (nghịch) $ABC$ và $A_1B_1C$, nên ta được (6), cũng tức là:
$$AT_1 = BT_2, \qquad BT_1 = AT_2. \tag{10}$$

Mặt khác, chứng minh tương tự như (1) và (3) ở trên, ta đi đến kết luận: $MA_1$ là tiếp tuyến ở $A_1$ của đường tròn $v_1(A_1B_1C)$ và do đó ta được các hệ thức:
$$MC \cdot MT = MA_1^2 = MA \cdot MB = MC \cdot MT_2 \quad (= \mathcal{P}_{M/v_1(A_1B_1C)}).$$

Từ đó suy ra $MT = MT_2$, do đó $TAT_2B$ là một hình bình hành và vì vậy:
$$BT_2 = AT \quad \text{và} \quad AT_2 = BT. \tag{11}$$

Từ (10) và (11) suy ra $AT_1 = AT$, $BT_1 = BT$, do đó $\triangle ABT_1 =^* \triangle ABT$ và $T_1 = D_{AB}(T)$.

**Nhận xét.**
1. Nhiều bạn nhận xét rằng bài toán này chính là bài toán T5/211 cho PTCS, đã đăng trên tạp chí THvTT số 211 ra tháng 01/1995 (chỉ có thay đổi cách phát biểu đôi chút).
2. Ta vẫn có kết quả như trên khi tam giác $ABC$ có góc $\widehat{C}$ tù. Thật vậy, sử dụng góc có hướng giữa hai đường thẳng, các hệ thức (1) $\to$ (9) vẫn đúng khi viết chúng dưới dạng góc có hướng; chẳng hạn, các hệ thức (8) và (9) được viết lại như sau:
$$(AB, AT) = (AT_1, AB), \tag{8'}$$
$$(BT, BA) = (BA, BT_1). \tag{9'}$$
Như vậy, giả thiết tam giác $ABC$ phải nhọn là không cần thiết, chỉ cần giả thiết tam giác $ABC$ không vuông ở $C$ mà thôi (để $A_1 \not\equiv B_1$).

*Nguyễn Đăng Phát*

---

## Bài T10/229

**Đề bài.** Gọi $G$ là trọng tâm của tứ diện $ABCD$, nội tiếp mặt cầu $(O)$. Các đường thẳng $AG, BG, CG$ và $DG$ cắt lại $(O)$ theo thứ tự ở $A_1, B_1, C_1$ và $D_1$. Chứng minh rằng:
$$GA_1 + GB_1 + GC_1 + GD_1 \ge GA + GB + GC + GD. \tag{*}$$

**Lời giải** *(của nhiều bạn)*.

Gọi $R$ là bán kính mặt cầu $(O)$, thì ta có:
$$GA \cdot GA_1 = GB \cdot GB_1 = GC \cdot GC_1 = GD \cdot GD_1 = \mathcal{P}_{G/(O)} = R^2 - OG^2.$$

Do đó ta được:
$$GA_1 + GB_1 + GC_1 + GD_1 = (R^2 - OG^2)\left(\frac{1}{GA} + \frac{1}{GB} + \frac{1}{GC} + \frac{1}{GD}\right). \tag{1}$$

Lại có:
$$\begin{aligned}
4(R^2 - OG^2) &= \overrightarrow{OA}^2 + \overrightarrow{OB}^2 + \overrightarrow{OC}^2 + \overrightarrow{OD}^2 - 4OG^2 \\
&= (\overrightarrow{OG} + \overrightarrow{GA})^2 + (\overrightarrow{OG} + \overrightarrow{GB})^2 + (\overrightarrow{OG} + \overrightarrow{GC})^2 + (\overrightarrow{OG} + \overrightarrow{GD})^2 - 4OG^2 \\
&= GA^2 + GB^2 + GC^2 + GD^2 + 2\overrightarrow{OG}\cdot(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD}) \\
&= GA^2 + GB^2 + GC^2 + GD^2 \ge \frac{1}{4}(GA + GB + GC + GD)^2,
\end{aligned}$$
hay là:
$$R^2 - OG^2 \ge \frac{1}{16}(GA + GB + GC + GD)^2. \tag{2}$$

Mặt khác, ta lại có (theo bất đẳng thức Côsi):
$$(GA + GB + GC + GD)\left(\frac{1}{GA} + \frac{1}{GB} + \frac{1}{GC} + \frac{1}{GD}\right) \ge 16. \tag{3}$$

Từ (1), (2) và (3) ta được (*), đ.p.c.m.

Dấu đẳng thức xảy ra khi và chỉ khi $GA = GB = GC = GD$ ($= R$), nghĩa là $G \equiv O$, và tứ diện $ABCD$ là gần đều (có thể chứng minh điều này bằng phương pháp véctơ).

**Nhận xét.**
1. Khá đông các bạn tham gia giải bài toán trên và đều cho lời giải đúng; tuy nhiên một số bạn trình bày lời giải còn rườm rà.
2. Bạn Phùng Đức Tuấn (10CT PTNK Hải Hưng) và bạn Trần C Hà (11CT PTNK Đồng Hới, Quảng Bình) đã đề xuất và cho lời giải đúng bài toán tổng quát hơn: *Nếu $G$ là trọng tâm của hệ $n$ điểm $\{A_i \mid i = 1, 2, \dots, n\}$ nằm trên mặt cầu $(O)$ và các đường thẳng $A_iG$ cắt lại $(O)$ ở $A'_i$ ($i = 1, 2, \dots, n$), thì ta có bất đẳng thức:*
$$\sum_{i=1}^n GA'_i \ge \sum_{i=1}^n GA_i.$$
*Dấu đẳng thức đạt được khi và chỉ khi $G \equiv O$.*

*Nguyễn Đăng Phát*

---

## Bài L1/229

**Đề bài.** Một con lắc lò xo có khối lượng $m = 200\,\text{g}$ và dao động bởi chu kì $T = 2\,\text{s}$. Tại thời điểm $t = 1\,\text{s}$ con lắc có vận tốc $v = -25\sqrt{2}\,\pi \cdot 10^{-3}\,\text{m/s}$ và có thế năng $W_t = 125\pi^2 \cdot 10^{-6}\,\text{J}$. Hãy viết phương trình dao động của con lắc và tính năng lượng của nó.

**Hướng dẫn giải.** Phương trình dao động điều hòa có dạng:
$$x = A\sin(\omega t + \varphi) \tag{1}$$
với $\omega = \dfrac{2\pi}{T} = \pi$ và $k = m\omega^2$. Từ điều kiện đã cho $v = -25\sqrt{2}\,\pi \cdot 10^{-3}\,\text{m/s}$ và $W_t = \dfrac{kx^2}{2} = 125\pi^2 \cdot 10^{-6}\,\text{J}$, thay vào (1), giải ra ta được $A = 5\,\text{cm}$, $\varphi = -\dfrac{\pi}{4}$, suy ra:
$$x = 5\sin\left(\pi t - \frac{\pi}{4}\right) \text{ (cm)}.$$

Năng lượng của con lắc:
$$W = W_đ + W_t = W_{t\max} = \frac{kA^2}{2} = \frac{m\omega^2 A^2}{2} = 250 \cdot \pi^2 \cdot 10^{-6}\,\text{J}.$$

**Nhận xét.** Các em có lời giải đúng: Trần Quang Vinh, Trương Cao Cường (12 Toán chuyên Lê Khiết, Quảng Ngãi), Hán Văn Thắng, Vũ Mạnh Hùng (Thanh Hóa).

*Mai Anh*

---

## Bài L2/229

**Đề bài.** Cho mạch điện vẽ dưới, với $x + r = 48\,\Omega$, điện kế $G$ chỉ $0{,}8\,\text{A}$; vôn kế chỉ $24\,\text{V}$.

1. Tính điện trở $g$ của điện kế và $R_v$ của vôn kế.
2. Tính điện trở $x$ trong $2$ trường hợp chuyển $x$ sang mắc song song với $AB$ thì:
   a) Điện trở toàn mạch ngoài đạt công suất cực đại $P_{\max}$.
   b) Điện trở $x$ đạt công suất cực đại $P_{x\max}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-02-l2-229.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/229">
  <figcaption>Sơ đồ mạch điện Bài L2/229</figcaption>
</figure>

**Hướng dẫn giải.**

1. Ta có:
$$E = I(r + x) + R_2(I - I_g) + U_v \Rightarrow 80 = 48I + 40(I - 0{,}8) + 24 \Rightarrow I = 1\,\text{A}.$$
*(Chú thích: trong bản in gốc ghi nhầm $0{,}28$ ở dòng thay số, giá trị đúng theo đề là $I_g = 0{,}8\,\text{A}$, cho $88I = 88 \Rightarrow I = 1\,\text{A}$.)*

$$U_{AB} = R_2(I - I_g) + U_v = 32\,\text{V} \Rightarrow g = \frac{U_{AB}}{I_g} - R_1 = 10\,\Omega;$$
$$R_v = \frac{U_v}{I_v} = \frac{U_v}{I - I_g - \dfrac{U_v}{R_3}} = 600\,\Omega.$$

2. Ta có $R_{AB} = \dfrac{U_{AB}}{I} = 32\,\Omega$.

a) Khi $x$ chuyển sang $\parallel AB$ thì mạch ngoài có điện trở $R = \dfrac{32x}{32 + x}$ và có công suất $P$ thỏa mãn $EI = rI^2 + P$. Từ đó $\Delta = E^2 - 4rP \ge 0 \Rightarrow P_{\max} = \dfrac{E^2}{4r}$ khi $\Delta = 0$. So sánh với biểu thức tổng quát $P = \dfrac{RE^2}{(r + R)^2}$ ta thấy khi có $P_{\max}$ thì $R = r$, suy ra:
$$\frac{32x}{32 + x} = 48 - x \Rightarrow x = 32\,\Omega.$$

b) Gọi $I'$ là dòng qua $x$, $I_0'$ là dòng qua đoạn mạch $AB$ có chứa $R_1, R_2, g, R_3, R_v$. Ta có:
$$I' = I - I_0' = \frac{E - U}{r} - \frac{U}{R_{AB}} = \frac{E' - U}{r'}$$
với $E' = 80 \cdot \dfrac{32}{32 + r}$ và $r' = \dfrac{32r}{32 + r}$.

Từ đó $P_x$ đạt cực đại khi $x = r'$:
$$48 - r = \frac{32r}{32 + r} \Rightarrow r = 32\,\Omega \quad \text{và do đó } x = 16\,\Omega.$$

**Nhận xét.** Các em có lời giải đúng: Trần Mai Sơn Hà (11CL PTTH năng khiếu, Quảng Bình), Phan Văn Đức (11L PTTH Phan Bội Châu, Vinh, Nghệ An).

*Mai Anh*
