---
layout: thtt_article
title: "Giải bài kì trước (T1/519 – T12/519, L1/519 – L2/519)"
slug: "08-giai-bai-ki-truoc-519"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 523
month: 1
year: 2021
magazine_pages: "23–30"
pages: "23–30"
lang: vi
permalink: /thtt/523/08-giai-bai-ki-truoc-519/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/519

*Tìm các số nguyên dương $x, y$ sao cho $x^y + y^x = 23 - xy$.*

**Lời giải.** Ta viết lại điều kiện ở giả thiết là
$$x^y + y^x + xy = 23 \quad (*).$$

*Nhận xét:* Nếu $x \ge 3$ và $y \ge 3$ thì $x^y + y^x + xy \ge 3^3 + 3^3 + 9 = 27 + 27 + 9 = 63 > 23$, vì vậy ít nhất phải có một số trong hai số $x, y$ nhỏ hơn $3$.

- Nếu $x = 1$, thay vào $(*)$ được $1 + y + y = 23$, hay là $2y = 22$, suy ra $y = 11$, thỏa mãn.
- Nếu $x = 2$, thay vào $(*)$ được $2^y + y^2 + 2y = 23 \quad (**)$. Từ $(**)$ dễ thấy $y > 1$, với $y = 2$ thì vế trái của $(**)$ là số chẵn mà vế phải là số lẻ nên không thỏa mãn. Với $y = 3$ thay vào $(**)$ được $2^3 + 3^2 + 6 = 8 + 9 + 6 = 23$, thỏa mãn. Từ đó với $y > 3$ thì vế trái của đẳng thức $(**)$ lớn hơn $23$ nên không thỏa mãn.
- Nếu $x \ge 3$, thì từ nhận xét trên suy ra số $y \le 2$. Với $y = 1$, thay vào $(*)$ được $x + 1 + x = 23$, hay là $2x = 22$, suy ra $x = 11$, thỏa mãn. Với $y = 2$, thay vào $(*)$ được $x^2 + 2^x + 2x = 23 \quad (***)$. Với $x = 3$, thay vào $(***)$ được $3^2 + 2^3 + 6 = 9 + 8 + 6 = 23$, thỏa mãn. Từ đó với $x > 3$ thì vế trái của $(***)$ lớn hơn $23$, không thỏa mãn.

Vậy có $4$ bộ số nguyên dương $(x; y)$ thỏa mãn bài toán là $(1; 11)$, $(2; 3)$, $(3; 2)$, $(11; 1)$.

*Nhận xét.* Cách giải khác: Chú ý rằng số $x$ và số $y$ có thể đổi chỗ cho nhau trong đẳng thức $(*)$, từ nhận xét trên chỉ cần xét $x \le 3$ rồi xét tương tự với $y \le 3$. Bài toán được giải tương tự khi thay số $23$ bởi số lớn hơn ở vế phải của đẳng thức $(*)$. (Nhiều bạn đọc tại Hà Nội, Nghệ An, Quảng Trị, Quảng Ngãi có lời giải đúng.)

— **Nguyễn Việt Hải**

## Bài T2/519

*Cho tam giác $ABC$ vuông tại $A$, $AH$ là đường cao. Biết rằng $\dfrac{AH}{BC} = \dfrac{12}{25}$, tính tỷ số $\dfrac{AB}{AC}$.*

**Lời giải** *(của nhiều bạn)*. Theo định lý Pythagore ta có: $AB^2 + AC^2 = BC^2$ và $AB \cdot AC = AH \cdot BC = 2S_{ABC}$, do đó:
$$\frac{25}{12} = \frac{BC}{AH} = \frac{BC^2}{AH \cdot BC} = \frac{AB^2 + AC^2}{AB \cdot AC} = \frac{AB}{AC} + \frac{AC}{AB}.$$

Đặt $x = \dfrac{AB}{AC}$, ta có phương trình $x + \dfrac{1}{x} = \dfrac{25}{12}$. Giải ra ta có: $12x^2 - 25x + 12 = 0$ hay $(4x - 3)(3x - 4) = 0 \Rightarrow x = \dfrac{3}{4}$ hoặc $x = \dfrac{4}{3}$.

Vậy $\dfrac{AB}{AC} = \dfrac{3}{4}$ hoặc $\dfrac{AB}{AC} = \dfrac{4}{3}$.

*Nhận xét:* Tất cả các bạn gửi bài đều có lời giải đúng (Nghệ An, Sóc Trăng, Vĩnh Phúc, Hà Nội, Quảng Trị). Lưu ý: không gửi bài tập thể, bài gửi phải là bài giải cá nhân của riêng mỗi người.

— **Vũ Đình Hòa**

## Bài T3/519

*Cho $a, b$ là các số thực dương thỏa mãn $9a^2 + 9b^2 + 82ab + 10a + 10b \ge 1$. Chứng minh rằng $41a^2 + 41b^2 + 18ab \ge 3 - 2\sqrt{2}$.*

**Lời giải.** Áp dụng bất đẳng thức quen thuộc $4ab \le (a + b)^2$, ta có:
$$9a^2 + 9b^2 + 82ab + 10a + 10b = 9(a^2 + b^2 + 2ab) + 64ab + 10(a + b) \le 9(a + b)^2 + 16(a + b)^2 + 10(a + b).$$

Kết hợp với giả thiết, ta được:
$$25(a + b)^2 + 10(a + b) + 1 \ge 2 \Rightarrow \left[5(a + b) + 1\right]^2 \ge 2 \Rightarrow 5(a + b) + 1 \ge \sqrt{2} \Rightarrow a + b \ge \frac{\sqrt{2} - 1}{5}.$$

Dấu đẳng thức xảy ra khi $a = b = \dfrac{\sqrt{2} - 1}{10}$. Do đó:
$$41a^2 + 41b^2 + 18ab = 41(a^2 + b^2 + 2ab) - 64ab \ge 41(a + b)^2 - 16(a + b)^2 = 25(a + b)^2 \ge (\sqrt{2} - 1)^2,$$
nghĩa là $41a^2 + 41b^2 + 18ab \ge 3 - 2\sqrt{2}$. Bất đẳng thức được chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = \dfrac{\sqrt{2} - 1}{10}$.

*Nhận xét.*
1) Trong lời giải, ta chỉ sử dụng bất đẳng thức $4ab \le (a + b)^2$, kết hợp với giả thiết, suy ra $a + b \ge \dfrac{\sqrt{2} - 1}{5}$, sau đó chứng minh $41a^2 + 41b^2 + 18ab \ge 25(a + b)^2 \ge (\sqrt{2} - 1)^2$.
2) Có thể giải bài toán theo cách khác: Phân tích
$$9a^2 + 9b^2 + 82ab + 10a + 10b = (9a + b)(a + 9b) + (9a + b) + (a + 9b);$$
$$41a^2 + 41b^2 + 18ab = \frac{1}{2}\left[(9a + b)^2 + (a + 9b)^2\right].$$
Đặt $x = 9a + b$; $y = a + 9b$. Bài toán trở thành: *Cho các số thực dương $x, y$ thỏa mãn $xy + x + y \ge 1$. Chứng minh rằng $\dfrac{1}{2}(x^2 + y^2) \ge 3 - 2\sqrt{2}$.* Ta được bài toán gọn hơn. (Các bạn đọc ở Phú Thọ, Nghệ An, Hà Nội, Hưng Yên có lời giải tốt.)

— **Nguyễn Anh Dũng**

## Bài T4/519

*Cho hình thoi $ABCD$ có $\widehat{ABC} = 60^\circ$, hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Đường thẳng $d$ bất kỳ đi qua điểm $D$ cắt các tia đối của các tia $AB, CB$ lần lượt tại $E, F$ ($E \ne A, F \ne C$). Gọi $M$ là giao điểm của $CE$ và $AF$, $H$ là giao điểm của $OM$ và $EF$. Chứng minh rằng bốn điểm $A, C, D, H$ cùng nằm trên một đường tròn.*

**Lời giải.** Vì $ABCD$ là hình thoi có $\widehat{ABC} = 60^\circ$, suy ra $AB = AC = BC = AD = CD$, ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-08-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/519">
</figure>

$$\frac{AC}{AE} = \frac{AD}{AE} = \frac{BF}{BE} = \frac{CF}{CD} = \frac{CF}{AC}.$$
Hơn nữa $\widehat{ACF} = \widehat{EAC} = 120^\circ$, suy ra:
$$\triangle EAC \sim \triangle ACF \Rightarrow \widehat{ECA} = \widehat{AFC} \text{ hay } \widehat{ACM} = \widehat{MAD}$$
nên $AD$ là tiếp tuyến của đường tròn $(ACM)$ (1).

Mặt khác, $\widehat{DAC} = \widehat{ACB} = 60^\circ$ nên $AD$ là tiếp tuyến của đường tròn $(ACB)$ (2). Từ (1) và (2) suy ra $ABCM$ là tứ giác nội tiếp (đường tròn qua $A, C$, tiếp xúc với $AD$).

Gọi $H'$ là giao điểm thứ hai của đường tròn $(AME)$ với $EF$, ta có $\widehat{MH'E} = \widehat{MAB} = \widehat{MCF} \Rightarrow$ tứ giác $MCFH'$ nội tiếp. Mặt khác, $\widehat{ACM} = \widehat{CFM}$ nên $AC$ là tiếp tuyến của đường tròn $(MCF)$; ...

> *Lưu ý về bản lưu trữ:* Trang 25 của bản in gốc (gồm phần cuối lời giải Bài T4/519, lời giải Bài T5/519 và Bài T6/519) bị thiếu trong bản quét lưu trữ (thay thế nhầm bằng trang 22 của Số 519). Phần nhận xét Bài T6/519 ở đầu trang 26 cho biết đây là bài toán giải hệ phương trình chứa căn thức, thường đặt ẩn phụ để chuyển về phương trình không còn chứa căn thức (nhiều bạn đọc tại Hà Nội, Quảng Bình, Thừa Thiên Huế, Quảng Nam, Đồng Tháp, Phú Yên, Bình Định có lời giải tốt — **Phạm Thị Bạch Ngọc**).

## Bài T7/519

*Cho hàm số $f(x) = x^2 - x + 1$. Đặt $f_1(x) = f(x)$ và $f_n(x) = f(f_{n-1}(x))$, $\forall n \ge 2$ và $n$ là số nguyên dương. Tìm hệ số của $x^2$ trong khai triển thành đa thức của $f_{2021}(x)$.*

**Lời giải.** Giả sử $f_n(x) = a_n + b_n x + c_n x^2 + x^3 g_n(x)$, trong đó $g_n(x)$ là đa thức. Ta có: $a_1 = 1$, $b_1 = -1$, $c_1 = 1$. Từ giả thiết
$$f_{n+1}(x) = f_n^2(x) - f_n(x) + 1 = \left(a_n + b_n x + c_n x^2 + x^3 g_n(x)\right)^2 - a_n - b_n x - c_n x^2 - x^3 g_n(x) + 1,$$
ta suy ra $a_{n+1} = a_n^2 - a_n + 1$; $b_{n+1} = 2a_n b_n - b_n$; $c_{n+1} = 2a_n c_n + b_n^2 - c_n$, $\forall n \ge 1$. Do đó chứng minh bằng quy nạp ta thấy ngay $a_n = 1$; $b_n = -1$; $\forall n \ge 1$, $c_{n+1} = c_n + 1$, $\forall n \ge 1$. Suy ra $c_n = n$, $\forall n \ge 1$. Vậy hệ số của $x^2$ trong khai triển thành đa thức của $f_{2021}$ bằng $2021$.

*Nhận xét.* Đây là bài toán xác định hệ số của đa thức dạng cơ bản. (Các bạn đọc tại Hà Nội, Quảng Nam, Sóc Trăng có lời giải đúng.)

— **Nguyễn Minh Đức**

## Bài T8/519

*Tìm điểm $M$ nằm trong tứ diện $ABCD$ sao cho tích các khoảng cách từ $M$ đến bốn mặt của tứ diện $ABCD$ lớn nhất.*

**Lời giải.** Gọi $d_1, d_2, d_3, d_4$ lần lượt là khoảng cách từ điểm $M$ đến các mặt phẳng $(BCD), (ACD), (ABD), (ABC)$; $h_1, h_2, h_3, h_4$ lần lượt là khoảng cách từ $A, B, C, D$ đến các mặt phẳng $(BCD), (ACD), (ABD), (ABC)$. Kí hiệu $V_1, V_2, V_3, V_4, V$ lần lượt là thể tích các khối tứ diện $MBCD, MACD, MABD, MABC$ và $ABCD$, khi đó:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-08-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/519: Tứ diện ABCD và điểm M bên trong">
</figure>

$$\frac{d_1}{h_1} + \frac{d_2}{h_2} + \frac{d_3}{h_3} + \frac{d_4}{h_4} = \frac{V_1}{V} + \frac{V_2}{V} + \frac{V_3}{V} + \frac{V_4}{V} = 1.$$

Áp dụng bất đẳng thức Cauchy cho bốn số dương $\dfrac{d_1}{h_1}, \dfrac{d_2}{h_2}, \dfrac{d_3}{h_3}, \dfrac{d_4}{h_4}$ ta được:
$$1 = \frac{d_1}{h_1} + \frac{d_2}{h_2} + \frac{d_3}{h_3} + \frac{d_4}{h_4} \ge 4\sqrt[4]{\frac{d_1}{h_1} \cdot \frac{d_2}{h_2} \cdot \frac{d_3}{h_3} \cdot \frac{d_4}{h_4}} \Rightarrow d_1 \cdot d_2 \cdot d_3 \cdot d_4 \le \frac{h_1 \cdot h_2 \cdot h_3 \cdot h_4}{256} \quad (\text{không đổi}).$$

Từ đó tích $d_1 \cdot d_2 \cdot d_3 \cdot d_4$ lớn nhất khi và chỉ khi
$$\begin{cases} \dfrac{d_1}{h_1} = \dfrac{d_2}{h_2} = \dfrac{d_3}{h_3} = \dfrac{d_4}{h_4} \\ \dfrac{d_1}{h_1} + \dfrac{d_2}{h_2} + \dfrac{d_3}{h_3} + \dfrac{d_4}{h_4} = 1 \end{cases} \Leftrightarrow \frac{d_1}{h_1} = \frac{d_2}{h_2} = \frac{d_3}{h_3} = \frac{d_4}{h_4} = \frac{1}{4} \Leftrightarrow \frac{V_1}{V} = \frac{V_2}{V} = \frac{V_3}{V} = \frac{V_4}{V} = \frac{1}{4}.$$

Điều này tương đương với $M$ là trọng tâm của tứ diện $ABCD$.

*Nhận xét.* Bài T8/519 là sự mở rộng trong không gian của bài toán sau trong mặt phẳng: *Cho tam giác $ABC$. Tìm điểm $M$ trong tam giác để tích các khoảng cách từ $M$ đến các cạnh $BC, CA, AB$ lớn nhất.* (Ba bạn đọc tại Hà Nội, Bình Định, Đồng Tháp có lời giải tốt.)

— **Hồ Quang Vinh**

## Bài T9/519

*Tồn tại hay không một tam giác thỏa mãn sin của góc thứ nhất bằng côsin của góc thứ hai và bằng tang của góc thứ ba?*

**Lời giải** *(của tác giả và nhiều bạn)*. Ta phải tìm tam giác $ABC$ hay ba góc $A, B, C$ thỏa mãn các điều kiện
$$\begin{cases} 0 < A, B, C < \pi;\; C \ne \dfrac{\pi}{2} \\ A + B + C = \pi \\ \sin A = \cos B = \tan C. \end{cases}$$

Do $0 < A < \pi$ nên $\sin A > 0$. Suy ra $\cos B > 0$ và $\tan C > 0$, hay $B$ và $C$ là các góc nhọn.

Ta có: $\sin A = \cos B \Leftrightarrow \cos\left(\dfrac{\pi}{2} - A\right) = \cos B \Leftrightarrow \dfrac{\pi}{2} - A = B + k2\pi$ hoặc $\dfrac{\pi}{2} - A = -B + k2\pi$.

- **TH1:** $\dfrac{\pi}{2} - A = B + k2\pi \Leftrightarrow A + B = \dfrac{\pi}{2}$. Vô lí vì khi đó $C = \dfrac{\pi}{2}$.
- **TH2:** $\dfrac{\pi}{2} - A = -B + k2\pi \Leftrightarrow A = \dfrac{\pi}{2} + B$. Ta có:
$$\cos B = \tan C \Leftrightarrow \cos B = \tan\left(\pi - (A + B)\right) \Leftrightarrow \cos B = \tan\left(\pi - \left(\frac{\pi}{2} + B + B\right)\right)$$
$$\Leftrightarrow \cos B = \tan\left(\frac{\pi}{2} - 2B\right) \Leftrightarrow \cos B = \cot 2B \Leftrightarrow \cos B = \frac{\cos 2B}{\sin 2B} \Leftrightarrow \cos B \sin 2B = \cos 2B$$
$$\Leftrightarrow 2\sin B \cos^2 B = 1 - 2\sin^2 B \Leftrightarrow 2\sin B(1 - \sin^2 B) = 1 - 2\sin^2 B \Leftrightarrow 2\sin^3 B - 2\sin^2 B - 2\sin B + 1 = 0.$$

Đặt $t = \sin B$. Hàm số $f(t) = 2t^3 - 2t^2 - 2t + 1$ liên tục trên đoạn $[0, 1]$ có $f(0) = 1$ và $f(1) = -1$ nên có nghiệm $t_0 \in [0, 1]$. Suy ra tồn tại góc $B$ sao cho $\sin B = t_0$. Vậy tồn tại tam giác $ABC$ thỏa mãn điều kiện đầu bài.

*Nhận xét.* Bài này dễ, đa số các bạn giải đúng. Bạn Trương Thị Thu Hà đã dùng máy tính để giải phương trình $2t^3 - 2t^2 - 2t + 1 = 0$ được $t_1 \approx -0{,}85$; $t_2 \approx 1{,}45$; $t_3 \approx 0{,}4030317168$. Vậy phương trình chỉ có duy nhất nghiệm $\sin B = t_3 \approx 0{,}4030317168 \Leftrightarrow B \approx 23^\circ 46' 4{,}24''$. Do đó $A \approx 113^\circ 46' 4{,}24''$; $C \approx 42^\circ 27' 51{,}52''$. (Nhiều bạn đọc tại Bình Định, Đồng Tháp, Hà Nội, Hưng Yên, Quảng Bình, Sóc Trăng giải đúng.)

— **Tạ Duy Phượng**

## Bài T10/519

*Cho dãy số $(a_n)$ xác định bởi $a_0 = \dfrac{1}{2}$ và $a_{n+1} = \dfrac{4n + 5}{4n + 6}a_n$, $\forall n \ge 0$. Đặt $b_n = \sum_{i=0}^{n} a_i$. Tính giới hạn $\lim_{n \to +\infty} \dfrac{b_n}{n}$.*

**Lời giải** *(theo đa số các bạn)*. Ta có:
$$a_{n+1} = \frac{4n + 5}{4n + 6}a_n \Leftrightarrow (4n + 6)a_{n+1} = (4n + 5)a_n$$
$$\Leftrightarrow [4(n + 1) + 2]a_{n+1} = (4n + 2)a_n + 3a_n \Leftrightarrow a_n = \frac{[4(n + 1) + 2]a_{n+1} - (4n + 2)a_n}{3}.$$

Suy ra:
$$b_n = \sum_{i=0}^{n} a_i = \frac{1}{3}\sum_{i=0}^{n} \left([4(i + 1) + 2]a_{i+1} - (4i + 2)a_i\right) = \frac{1}{3}\left[(4n + 6)a_{n+1} - 1\right].$$

Từ giả thiết, ta có: $a_n = \dfrac{1}{2} \cdot \dfrac{5}{6} \cdots \dfrac{4n + 1}{4n + 2} = \prod_{k=0}^{n} \dfrac{4k + 1}{4k + 2}$.

Xét các dãy: $c_n = \prod_{k=0}^{n} \dfrac{4k + 2}{4k + 3}$, $d_n = \prod_{k=0}^{n} \dfrac{4k + 3}{4k + 4}$, $h_n = \prod_{k=0}^{n} \dfrac{4k + 4}{4k + 5}$. Từ hệ thức
$$\frac{4k + 1}{4k + 2} < \frac{4k + 2}{4k + 3} < \frac{4k + 3}{4k + 4} < \frac{4k + 4}{4k + 5},$$
suy ra $a_n < c_n < d_n < h_n$. Do đó
$$a_n^4 < a_n c_n d_n h_n = \frac{1}{4n + 5} \quad \text{hay} \quad a_n < \frac{1}{\sqrt[4]{4n + 5}}.$$

Vậy nên
$$b_n = \frac{1}{3}\left[(4n + 6)a_{n+1} - 1\right] < \frac{1}{3}\left(\frac{4n + 6}{\sqrt[4]{4n + 9}} - 1\right).$$

Nhận xét rằng $a_n > 0$ nên $b_n > -\dfrac{1}{3}$, $\forall n \in \mathbb{N}$. Suy ra:
$$-\frac{1}{3} < b_n < \frac{1}{3}\left(\frac{4n + 6}{\sqrt[4]{4n + 9}} - 1\right) \Leftrightarrow -\frac{1}{3n} < \frac{b_n}{n} < \frac{1}{3}\left(\frac{4n + 6}{n\sqrt[4]{4n + 9}} - \frac{1}{n}\right).$$

Vì $\lim_{n \to +\infty}\left(-\dfrac{1}{3n}\right) = 0$ và $\lim_{n \to +\infty}\dfrac{1}{3}\left(\dfrac{4n + 6}{n\sqrt[4]{4n + 9}} - \dfrac{1}{n}\right) = 0$ nên theo định lý kẹp thì $\lim_{n \to +\infty} \dfrac{b_n}{n} = 0$.

*Nhận xét.* Đây là dạng toán giới hạn của dãy số sinh bởi hàm phân tuyến tính. Các bạn hiểu về định lý Cesaro hoặc về ước lượng của hàm logarit $x > \ln(1 + x) > \dfrac{x}{x + 1}$, $\forall x \in \mathbb{R}^+$ sẽ cho lời giải đúng theo cách khác. (Các bạn đọc tại Bà Rịa – Vũng Tàu, Hưng Yên, Sóc Trăng có lời giải đúng.)

— **Nguyễn Văn Mậu**

## Bài T11/519

*Cho các số thực $a, b, c \in [1; 5]$ thay đổi và thỏa mãn $a + b + c = 9$. Tìm giá trị lớn nhất và nhỏ nhất của các biểu thức sau:*
1) $P = abc$.
2) $F = ab + bc + ca$.
3) $S_\lambda = a^\lambda + b^\lambda + c^\lambda$, với $\lambda \in \{0\} \cup [1; +\infty)$ là hằng số.

**Lời giải** *(Câu 1, 2 và một phần câu 3 của bạn Nguyễn Huy Hoàng, 11T, THPT chuyên Lê Quý Đôn, Bình Định)*.

**2)**
- *Tìm giá trị lớn nhất của $F$.* Ta có: $F = ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = 27$. Dấu bằng xảy ra khi $a = b = c = 3 \in [1; 5]$. Vậy $\max F = 27$.
- *Tìm giá trị nhỏ nhất của $F$.* Không giảm tổng quát giả sử $a = \min\{a, b, c\}$, suy ra $a \in [1; 3]$. Vì $b, c \in [1; 5]$ nên $(b - 5)(c - 5) \ge 0 \Rightarrow bc \ge 5(b + c) - 25$. Vậy
$$ab + bc + ca = a(b + c) + bc \ge a(b + c) + 5(b + c) - 25 = a(9 - a) + 5(9 - a) - 25 = (a - 1)(3 - a) + 23 \ge 23.$$
Dấu bằng xảy ra khi $a = 1, b = 3, c = 5 \in [1; 5]$. Vậy $\min F = 23$.

**1)** Ta có: $abc \le \left(\dfrac{a + b + c}{3}\right)^3 = 27$. Dấu bằng xảy ra khi $a = b = c = 3 \in [1; 5]$. Vậy $\max P = 27$.

Do $a, b, c \in [1; 5]$ nên $(a - 1)(b - 1)(c - 1) \ge 0 \Leftrightarrow abc \ge (ab + bc + ca) - (a + b + c) + 1 = F - 8 \ge 23 - 8 = 15$ (theo câu 2). Dấu bằng xảy ra khi $a = 1, b = 3, c = 5 \in [1; 5]$. Vậy $\min P = 15$.

**3)** Ta chứng minh $S_\lambda \ge 3^{\lambda + 1}$ (1). Với $\lambda = 0$, $\lambda = 1$, bất đẳng thức (1) đúng.

Xét $\lambda > 1$. Xét hàm số $f(x) = x^\lambda$, $x > 0$. Ta có $f'(x) = \lambda x^{\lambda - 1}$, $f''(x) = \lambda(\lambda - 1)x^{\lambda - 2} > 0$. Do đó $f(x)$ là hàm lồi trên $(0; +\infty)$. Sử dụng bất đẳng thức Jensen với $a, b, c \in (0; +\infty)$ ta có:
$$f(a) + f(b) + f(c) \ge 3f\left(\frac{a + b + c}{3}\right) = 3f(3) \Leftrightarrow S_\lambda = a^\lambda + b^\lambda + c^\lambda \ge 3 \cdot 3^\lambda = 3^{\lambda + 1}.$$
Dấu đẳng thức xảy ra khi $a = b = c = 3 \in [1; 5]$. Vậy $\min S_\lambda = 3^{\lambda + 1}$.

- *Tìm giá trị lớn nhất của $S_\lambda$ (của tác giả bài toán).* Giả sử $b = \max\{a, b, c\}$, khi đó $b \in [3; 5]$. Vì $c = 9 - a - b \in [1; 5]$ nên $4 - b \le a \le 8 - b$. Xét hàm số $f(x) = x^\lambda + b^\lambda + (9 - x - b)^\lambda$ với $x \in [1; 8 - b]$ có $f'(x) = \lambda x^{\lambda - 1} - \lambda(9 - x - b)^{\lambda - 1}$.

Bảng biến thiên của hàm $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-08-t11-1.svg' | relative_url }}" alt="Bảng biến thiên của hàm f(x) trong Bài T11/519">
</figure>

Từ bảng biến thiên ta thấy: $f(x) \le f(1) = 1 + b^\lambda + (8 - b)^\lambda$, $\forall x \in [1; 8 - b]$. Ta có:
$$S_\lambda = a^\lambda + b^\lambda + (9 - a - b)^\lambda = f(a) \le 1 + b^\lambda + (8 - b)^\lambda \quad (2)$$
(do $a \in [1; 8 - b]$). Dấu "$=$" ở (2) xảy ra khi $a = 1$ hoặc $a = 8 - b$.

Xét hàm số $h(x) = x^\lambda + (8 - x)^\lambda$ có $h'(x) = \lambda x^{\lambda - 1} - \lambda(8 - x)^{\lambda - 1}$, $h'(x) = 0 \Leftrightarrow x = 4$. Ta có BBT của $h(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-08-t11-2.svg' | relative_url }}" alt="Bảng biến thiên của hàm h(x) trong Bài T11/519">
</figure>

Vậy $h(x) \le h(3) = 3^\lambda + 5^\lambda$, $\forall x \in [3; 5]$. Do đó
$$1 + b^\lambda + (8 - b)^\lambda = 1 + h(b) \le 1 + h(3) = 1 + 3^\lambda + 5^\lambda \quad (3)$$
(do $b \in [3; 5]$). Theo (2) ta có $S_\lambda \le 1 + b^\lambda + (8 - b)^\lambda$ nên từ (3) có $S_\lambda \le 1 + 3^\lambda + 5^\lambda$. Đẳng thức xảy ra, chẳng hạn khi $a = 1, b = 3, c = 5$. Vậy giá trị lớn nhất của $S_\lambda$ là $1 + 3^\lambda + 5^\lambda$.

*Nhận xét.* Ngoài bạn Hoàng, không có bạn nào khác tham gia giải bài toán này.

— **Đặng Hùng Thắng**

## Bài T12/519

*Cho tam giác $ABC$ không đều với $G$ là trọng tâm tam giác. Các đường thẳng $AG, BG, CG$ theo thứ tự cắt lại đường tròn ngoại tiếp các tam giác $GBC, GCA, GAB$ tương ứng tại $D, E, F$. Chứng minh rằng đường thẳng Euler của các tam giác $DBC, ECA, FAB$ đồng quy.*

**Lời giải** *(theo bạn Nguyễn Huy Hoàng, 11T, THPT chuyên Lê Quý Đôn, Bình Định)*.

Ta cần có hai bổ đề.

**Bổ đề 1.** *Cho hai đường tròn $(O), (O')$ cắt nhau tại $A$ và $B$. Đường thẳng $m$ qua $B$ và theo thứ tự cắt $(O), (O')$ tại $M, M'$. Đường thẳng $n$ qua $B$ và theo thứ tự cắt $(O), (O')$ tại $N, N'$. Khi đó:*
1) *Các tam giác $AMM', ANN'$ đồng dạng cùng hướng.*
2) *Các tam giác $AMN, AM'N'$ đồng dạng cùng hướng.*

**Bổ đề 2.** *Nếu các tam giác $ABC, A'B'C'$ đồng dạng cùng hướng và $d, d'$ theo thứ tự là đường thẳng Euler của chúng thì*
$$(d, d') \equiv (BC, B'C') \equiv (CA, C'A') \equiv (AB, A'B') \pmod{\pi}.$$

Phép chứng minh hai bổ đề trên rất đơn giản, không trình bày ở đây.

*Trở lại giải bài toán T12/519.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-08-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/519">
</figure>

Gọi $d_1, d_2, d_3$ theo thứ tự là đường thẳng Euler của các tam giác $DBC, ECA, FAB$; $G_1, G_2, G_3$ theo thứ tự là trọng tâm của các tam giác $DBC, ECA, FAB$; $(O)$ là đường tròn ngoại tiếp tam giác $ABC$; $M$ là trung điểm của $BC$; $K$ là giao điểm của $d_2$ và $d_3$.

Vì $B, C, D, G$ cùng thuộc một đường tròn nên
$$\overline{MB} \cdot \overline{MC} = \overline{MG} \cdot \overline{MD} = \frac{1}{3}\overline{MA} \cdot 3\overline{MG_1} = \overline{MA} \cdot \overline{MG_1}.$$

Do đó $G_1$ thuộc $(O)$. Tương tự $G_2, G_3$ thuộc $(O)$ (1). Theo bổ đề 1, các tam giác $AEC, ABF$ đồng dạng cùng hướng. Do đó các tam giác $AG_2 E, AG_3 B$ đồng dạng cùng hướng. Vậy, theo bổ đề 2, ta có:
$$(KG_2, KG_3) \equiv (d_2, d_3) \equiv (AE, AB) \equiv (AG_2, AG_3) \pmod{\pi}.$$

Do đó $K, G_1, G_2, A$ (chính xác là $K, G_2, G_3, A$) cùng thuộc một đường tròn (2). Từ (1) và (2) $\Rightarrow K$ thuộc $(O)$. Xét hai trường hợp:

- **Trường hợp 1.** $K \equiv G_1$. Đương nhiên $d_1, d_2, d_3$ đồng quy (tại $K$).
- **Trường hợp 2.** $K \ne G_1$. Theo bổ đề 1, các tam giác $CEA, CBD$ đồng dạng cùng hướng. Do đó các tam giác $CG_2 E, CG_1 B$ đồng dạng cùng hướng. Vậy, theo bổ đề 2, ta có:
$$(d_1, KG_1) \equiv (d_1, d_2) + (KG_2, KG_1) \equiv (CE, CB) + (CG_2, CG_1) \pmod{\pi}$$
$$\equiv (CG_1, CG_2) + (CG_2, CG_1) \equiv (CG_1, CG_1) \equiv 0 \pmod{\pi}.$$

Từ đó, chú ý rằng $G_1$ thuộc $d_1$, suy ra $d_1 \equiv KG_1$. Điều đó có nghĩa là $K$ thuộc $d_1$. Vậy $d_1, d_2, d_3$ đồng quy (tại $K$). Tóm lại, trong cả hai trường hợp, ta đều có $d_1, d_2, d_3$ đồng quy (tại $K$).

*Nhận xét.* Bài toán này không khó, khá nhiều bạn tham gia giải. Tuy nhiên, vì không biết sử dụng góc định hướng nên lời giải của nhiều bạn còn dài. (Các bạn đọc tại Bắc Ninh, Hưng Yên, Phú Yên, Bình Phước, TP. Hồ Chí Minh, Sóc Trăng có lời giải tương đối tốt.)

— **Nguyễn Minh Hà**

## Bài L1/519

*Một vật dao động điều hòa theo phương trình $x = A\cos(5\pi t + \varphi)$. Tại thời điểm $t$, vật đang đi về phía vị trí cân bằng và tỉ số giữa thế năng và động năng của vật bằng $3$ $\left(\dfrac{W_{\text{t}}}{W_{\text{đ}}} = 3\right)$. Sau đó $\dfrac{1}{60}\text{ s}$ thì tỉ số đó bằng bao nhiêu?*

**Lời giải.** Tại thời điểm $t$ thì $\left(\dfrac{W_{\text{t}}}{W_{\text{đ}}} = 3\right)$, tức là
$$W_{\text{t}} = \frac{3}{4}W \quad (W \text{ là cơ năng của vật}) \quad \text{hay} \quad \frac{kx^2}{2} = \frac{3}{4}\frac{kA^2}{2} \Rightarrow x = \pm\frac{A\sqrt{3}}{2}.$$

Khi đó, ngọn của vectơ diễn tả dao động của vật ở $M$ hoặc $N$. $OM$ và $ON$ hợp với trục hoành một góc $\alpha$ xác định bởi:
$$\cos\alpha = \frac{\dfrac{A\sqrt{3}}{2}}{A} = \frac{\sqrt{3}}{2} \Rightarrow \alpha = \frac{\pi}{6}.$$

Sau thời gian $\Delta t = \dfrac{1}{60}\text{ s}$ thì vectơ dao động quay được một góc là: $\Delta\varphi = \omega\Delta t = 5\pi \cdot \dfrac{1}{60} = \dfrac{\pi}{12}$. Đến lúc đó, vectơ dao động sẽ đến $OM'$ hoặc $ON'$ hợp với trục hoành một góc: $\alpha' = \alpha + \Delta\varphi = \dfrac{\pi}{6} + \dfrac{\pi}{12} = \dfrac{\pi}{4}$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-08-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/519: Đường tròn pha dao động điều hòa">
</figure>

Lúc đó: $x = \pm\dfrac{A\sqrt{2}}{2}$. Do đó:
$$W_{\text{t}} = \frac{kx^2}{2} = \frac{1}{2}\frac{kA^2}{2} = \frac{W}{2} \Rightarrow \frac{W_{\text{t}}}{W_{\text{đ}}} = 1.$$

*Nhận xét.* Chúc mừng các bạn ở Đồng Tháp và Thừa Thiên Huế đã có lời giải đúng.

— **Đinh Thị Thái Quỳnh**

## Bài L2/519

*Có ba dụng cụ gồm điện trở thuần $R = 30\;\Omega$, cuộn cảm thuần $L$ và tụ điện $C$. Đặt điện áp xoay chiều $u = U_0\cos(\omega t + \varphi)\text{ (V)}$ lần lượt vào hai đầu đoạn mạch nối tiếp chứa $R, L$ và chứa $R, C$. Khi đó cường độ dòng điện trong mạch $i_1 = 6\cos\left(\omega t + \dfrac{\pi}{7}\right)\text{ (A)}$ và $i_2 = 6\cos\left(\omega t + \dfrac{10\pi}{21}\right)\text{ (A)}$. Đặt điện áp trên vào hai đầu đoạn mạch có $R, L, C$ mắc nối tiếp thì công suất tiêu thụ điện trên đoạn mạch lúc đó bằng bao nhiêu?*

**Lời giải.** Ta thấy trong hai trường hợp cường độ dòng điện hiệu dụng bằng nhau nên: $Z_1 = Z_2$ hay $Z_L = Z_C$. Do đó trường hợp $RL$ cường độ dòng điện chậm pha hơn $u$ một góc $\varphi$, còn trường hợp $RC$ cường độ dòng điện lại nhanh pha hơn $u$ một góc cũng bằng $\varphi$. Theo bài ra ta có:
$$\varphi = \frac{1}{2}\left(\frac{10\pi}{21} - \frac{\pi}{7}\right) = \frac{\pi}{6}.$$

Lại có: $\tan\dfrac{\pi}{6} = \dfrac{Z_L}{R} \Rightarrow Z_L = \dfrac{30}{\sqrt{3}} = 10\sqrt{3}\;(\Omega)$.

Hiệu điện thế hiệu dụng của nguồn là:
$$U = I \cdot Z_{RL} = \frac{6}{\sqrt{2}}\sqrt{(30)^2 + (10\sqrt{3})^2} = 60\sqrt{6}\;(\text{V}).$$

Khi cả $3$ phần tử mắc nối tiếp, xảy ra cộng hưởng nên:
$$P = \frac{U^2}{R} = 720\;(\text{W}).$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này.

— **Nguyễn Xuân Quang**
