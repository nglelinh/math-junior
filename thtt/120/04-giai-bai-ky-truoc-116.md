---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/116 – Bài 10/116)"
slug: "04-giai-bai-ky-truoc-116"
section: "Giải bài kỳ trước"
issue: 120
month: "7–8"
year: 1981
magazine_pages: "8–14"
lang: vi
permalink: /thtt/120/04-giai-bai-ky-truoc-116/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/116

**Đề bài.** Có 13 hòn bi, biết rằng trong đó có đúng 1 hòn có trọng lượng khác với 12 hòn khác. Hãy dùng một cân hai đĩa chỉ ra cách cân để sau 3 lần cân phát hiện được hòn bi đặc biệt đó.

**Lời giải.** Ta kí hiệu các hòn bi bằng các chữ cái. Đặc trưng hòn bi bình thường là $a$ và kí hiệu hòn bi cần tìm là $x$. Nếu $A$ là một tập hợp các hòn bi thì ta kí hiệu $m(A)$ là trọng lượng của tập hợp đó. Ta chia 13 hòn bi thành ba tập hợp:

$$A = \{a_1, a_2, a_3, a_4\}, \quad B = \{b_1, b_2, b_3, b_4\}, \quad C = \{c_1, c_2, c_3, c_4, c_5\}.$$

Có thể cân như sau:

**Lần cân 1.** Đặt $A, B$ lên hai đĩa cân để so sánh $m(A)$ và $m(B)$. Các lần cân tiếp theo phụ thuộc vào kết quả lần cân 1:

**1.** $m(A) = m(B)$. Trong trường hợp này $x \in C$.

*Lần cân 2.* So sánh $m(c_1, c_2, c_3)$ và $m(a_1, a_2, a_3)$ (để đơn giản, ta thay $m(\{c_1, c_2, c_3\})$ bằng $m(c_1, c_2, c_3)$).

- a) Nếu $m(c_1, c_2, c_3) = m(a_1, a_2, a_3)$ thì $x \in \{c_4, c_5\}$.
  *Lần cân 3.* So sánh trọng lượng của $c_4$ với trọng lượng của $a$ sẽ tìm ra $x$.
- b) $m(c_1, c_2, c_3) > m(a_1, a_2, a_3)$. Trong trường hợp này $x \in \{c_1, c_2, c_3\}$ và $m(x) > m(a)$.
  *Lần cân 3.* So sánh trọng lượng của $c_1$ và $c_2$ sẽ tìm được $x$.
- c) $m(c_1, c_2, c_3) < m(a_1, a_2, a_3)$. Trong trường hợp này $x \in \{c_1, c_2, c_3\}$ và $m(x) < m(a)$. Lần cân 3 như trường hợp trên.

**2.** $m(A) > m(B)$. Trong trường hợp này thì hoặc $x \in A$ hoặc $x \in B$, và

$$x \in A \Leftrightarrow m(x) > m(a), \qquad x \in B \Leftrightarrow m(x) < m(a).$$

*Lần cân 2.* So sánh $m(a_1, b_1, c_1)$ và $m(a_2, b_2, b_3)$.

- a) Nếu $m(a_1, b_1, c_1) = m(a_2, b_2, b_3)$ thì $x \in \{a_3, a_4, b_4\}$.
  *Lần cân 3.* So sánh $m(a_3)$ và $m(a_4)$. Nếu $m(a_3) = m(a_4)$ thì $x = b_4$; nếu $m(a_3) \ne m(a_4)$ thì hòn nào nặng hơn chính là $x$.
- b) Nếu $m(a_1, b_1, c_1) > m(a_2, b_2, b_3)$ thì $x \in \{a_1, b_2, b_3\}$.
  *Lần cân 3.* So sánh $m(b_2)$ và $m(b_3)$, nếu bằng nhau thì $x = a_1$, nếu khác nhau thì hòn nào nhẹ hơn chính là $x$.
- c) Nếu $m(a_1, b_1, c_1) < m(a_2, b_2, b_3)$ thì $x \in \{b_1, a_2\}$.
  *Lần cân 3.* So sánh một trong hai hòn đó với $a$ sẽ tìm ra $x$.

**3.** $m(A) < m(B)$. Lời giải tương tự trường hợp 2.

## Bài 2/116

**Đề bài.** Chứng minh rằng số $\underbrace{100\dots 01}_{2^n + 1\text{ chữ số}}$ chỉ có ước số dạng $2^{n+1}k + 1$. Từ đó suy ra số đó nguyên tố cùng nhau với số $1 \cdot 2 \cdot 3 \dots 2^{n+1}$.

**Lời giải.** Phần 2 của bài toán là hiển nhiên vì mọi ước số nguyên tố của số ta xét đều có dạng $2^{n+1}k + 1 > 2^{n+1}$.

Vì $\underbrace{100\dots 01}_{2^n + 1} = 10^{2^n} + 1$ nên bài toán của ta là trường hợp riêng của mệnh đề:

*«Với $A, B$ là các số tự nhiên và $(A, B) = 1$ thì số $A^{2^n} + B^{2^n}$ chỉ có ước số lẻ dạng $2^{n+1}k + 1$».*

Mệnh đề hiển nhiên đúng nếu ta chứng minh cho các ước số nguyên tố lẻ. Ta dùng qui nạp:

- Với $n = 0$, hiển nhiên mọi ước nguyên tố lẻ của $A + B$ chỉ có dạng $2k + 1 = 2^{0+1}k + 1$.
- Giả sử mệnh đề đúng với $n = N$, nghĩa là với $(A, B) = 1$ thì ước nguyên tố lẻ của $A^{2^N} + B^{2^N}$ chỉ có dạng $2^{N+1}k + 1$.

Với $(A, B) = 1$ thì $(A^2, B^2) = 1$. Vì $A^{2^{N+1}} + B^{2^{N+1}} = (A^2)^{2^N} + (B^2)^{2^N}$ nên ước số nguyên tố lẻ của nó chỉ có dạng $2^{N+1}k + 1$. Chỉ còn phải chứng minh $k$ chẵn.

Giả sử có một ước nguyên tố lẻ $p$ của $A^{2^{N+1}} + B^{2^{N+1}}$ là $p = 2^{N+1}k + 1$ mà $k$ lẻ. Thế thì

$$A^{p-1} + B^{p-1} = A^{2^{N+1}k} + B^{2^{N+1}k} = \left(A^{2^{N+1}}\right)^k + \left(B^{2^{N+1}}\right)^k$$

là bội của $A^{2^{N+1}} + B^{2^{N+1}}$, tức là bội của $p$.

Chú ý là $p$ nguyên tố cùng nhau với $A, B$. Theo định lý nhỏ Phéc-ma ta có:

$$A^{p-1} - 1 \,\vdots\, p, \quad B^{p-1} - 1 \,\vdots\, p \implies A^{p-1} + B^{p-1} - 2 \,\vdots\, p.$$

Vì đã có $A^{p-1} + B^{p-1}$ là bội của $p$, suy ra $2 \,\vdots\, p$, vô lý. Vậy chỉ có thể $k$ chẵn, và mệnh đề đúng với $n = N + 1$.

*Nhận xét:* Các bạn *Nguyễn Thanh Nhã* (12C7 Lê Quí Đôn, TP. Hồ Chí Minh), *Nguyễn Duy Thái Sơn* (12C2 Phù Cát, Nghĩa Bình), *Nguyễn Văn Kỳ Châu* (10 Nguyễn Du, Qui Nhơn) có lời giải tốt. — **P.H.**

## Bài 3/116

**Đề bài.** Tìm tất cả các số nguyên tố $x$ sao cho tổng

$$y = [\sqrt{1}] + [\sqrt{2}] + \dots + [\sqrt{x^2 - 1}]$$

cũng là số nguyên tố.

**Lời giải** *(của Trần Đạt Duy — 11C7, Bùi Thị Xuân, TP. Hồ Chí Minh).* Ta nhận xét thấy rằng

$$[\sqrt{n^2}] = [\sqrt{n^2 + 1}] = \dots = [\sqrt{(n+1)^2 - 1}] = n$$

$$\Rightarrow [\sqrt{n^2}] + [\sqrt{n^2 + 1}] + \dots + [\sqrt{(n+1)^2 - 1}] = (2n + 1)n.$$

Do đó

$$\begin{aligned}
y &= [\sqrt{1}] + [\sqrt{2}] + \dots + [\sqrt{x^2 - 1}] = \sum_{n=1}^{x-1} (2n + 1)n \\
  &= 2\sum_{n=1}^{x-1} n^2 + \sum_{n=1}^{x-1} n = \frac{(x - 1)x(2x - 1)}{3} + \frac{x(x - 1)}{2} = \frac{x(4x^2 - 3x - 1)}{6}.
\end{aligned}$$

Hay

$$4x^2 - 3x - 1 = \frac{6y}{x} \qquad (1)$$

$$\Rightarrow 6y \,\vdots\, x \qquad (2)$$

Do $x, y$ là hai số nguyên tố nên ta có $(2)$ khi và chỉ khi hoặc $6 \,\vdots\, x$ hoặc $x = y$. Từ $6 \,\vdots\, x \Rightarrow x = 2$ hoặc $x = 3$, khi đó từ $(1) \Rightarrow y = 3$ hoặc $y = 13$. Với $x = y$ từ $(1)$ ta có $y = -1$ và $y = 7/4$, hai giá trị này không thỏa mãn yêu cầu của đầu bài. Vậy nghiệm của bài toán là $x = 2$ và $x = 3$.

*Nhận xét:* Một số bạn sau khi đã dẫn ra được $(1)$ do không lợi dụng điều kiện $x$ và $y$ là hai số nguyên tố nên bị sa vào lập luận dài dòng.

## Bài 4/116

**Đề bài.** Gọi $S$ là số nhỏ nhất trong các số $x,\ y/x,\ z/t,\ 1/y,\ 1/z,\ t$, trong đó $x, y, z, t$ là các số thực dương. Hãy tìm miền giá trị của $S$ khi các số $x, y, z, t$ thay đổi.

**Lời giải.** Do $x, y, z, t$ là các số thực dương nên $S > 0$. Ngoài ra vì $S = \min\{x,\ y/x,\ z/t,\ 1/y,\ 1/z,\ t\}$ ta có $S \le x,\ S \le y/x,\ S \le z/t,\ S \le 1/y,\ S \le 1/z,\ S \le t$. Suy ra $S^6 \le 1 \Rightarrow S \le 1$. Vậy ta đã chứng minh được $S \in (0, 1]$.

Bây giờ ta chứng minh với mọi $k \in (0, 1]$ đều tồn tại một bộ số thực dương $x, y, z, t$ sao cho $\min\{x,\ y/x,\ z/t,\ 1/y,\ 1/z,\ t\} = k$.

Thực vậy, xét bộ số $x = y = z = t = k$ và để ý rằng

$$k \le 1 \le \frac{1}{k}$$

ta sẽ có

$$\min\{k,\ 1,\ 1,\ 1/k,\ 1/k,\ k\} = k.$$

Vậy khi $x, y, z, t$ thay đổi trên tập các số thực dương, $S$ sẽ nhận mọi giá trị trong nửa khoảng $(0, 1]$.

*Nhận xét:* Nhiều bạn vội vàng kết luận miền giá trị của $S$ là $(0, 1]$ sau khi mới chỉ chứng minh $S \in (0, 1]$ mà chưa chứng minh $S$ nhận mọi giá trị trong khoảng đó.

## Bài 5/116

**Đề bài.** Chứng minh bất đẳng thức

$$\cos^2 \frac{2\pi}{2n+1} + \cos^2 \frac{4\pi}{2n+1} + \dots + \cos^2 \frac{2n\pi}{2n+1} < \frac{n}{2}$$

với $n$ là số tự nhiên.

**Lời giải** *(của Nguyễn Duy Thái Sơn — lớp 12C2 cấp 3 Phù Cát 1, Nghĩa Bình).*

Đặt $S_1 = \sum_{k=1}^{n} \cos^2 \dfrac{2\pi k}{2n+1}$.

Chú ý rằng $2\cos^2 \alpha = 1 + \cos 2\alpha$, ta có

$$2S_1 = n + S_2, \qquad \text{trong đó } S_2 = \sum_{k=1}^{n} \cos \frac{4\pi k}{2n+1}.$$

Ta có:

$$\begin{aligned}
2S_2 \sin \frac{2\pi}{2n+1} &= \sum_{k=1}^{n} \left[ \sin \frac{(2k+1)2\pi}{2n+1} - \sin \frac{(2k-1)2\pi}{2n+1} \right] \\
&= \sin \frac{(2n+1)2\pi}{2n+1} - \sin \frac{2\pi}{2n+1} = -\sin \frac{2\pi}{2n+1}
\end{aligned}$$

$\Rightarrow S_2 = -\dfrac{1}{2}$. Do đó $2S_1 = n + S_2 = n - \dfrac{1}{2} \Rightarrow S_1 = \dfrac{n}{2} - \dfrac{1}{4} < \dfrac{n}{2}$.

*Nhận xét:* Hầu hết các bạn gửi lời giải bài này đều có lời giải gần tương tự như trên.

## Bài 6/116

**Đề bài.** Tính các góc của tam giác $ABC$, biết rằng

$$8R^3 h_a h_b h_c = 27\, OA^2 \cdot OB^2 \cdot OC^2$$

trong đó $R$ là bán kính đường tròn ngoại tiếp, $h_a, h_b, h_c$ là các đường cao và $O$ là tâm đường tròn nội tiếp tam giác đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-04-bai6-116.svg' | relative_url }}" alt="Hình minh họa Bài 6/116 — Tam giác ABC với đường tròn nội tiếp (O, r)">
</figure>

**Lời giải.** Ký hiệu $r, p, S$ thứ tự là bán kính đường tròn nội tiếp, nửa chu vi và diện tích $\triangle ABC$. Ta có:

$$\begin{aligned}
OA^2 &= \frac{r^2}{\sin^2(A/2)} = \frac{S}{p} \cdot \frac{(p - a)\tan(A/2)}{\sin^2(A/2)} \\
     &= \frac{2S}{p} \cdot \frac{p - a}{2\sin(A/2)\cos(A/2)} = \frac{a h_a}{p} \cdot \frac{p - a}{\sin A} = 2R h_a \frac{p - a}{p}
\end{aligned}$$

$$\Rightarrow \frac{OA^2}{h_a} = 2R \frac{p - a}{p}.$$

Tương tự:

$$\frac{OB^2}{h_b} = 2R \frac{p - b}{p}, \qquad \frac{OC^2}{h_c} = 2R \frac{p - c}{p}$$

$$\Rightarrow 2R = \frac{OA^2}{h_a} + \frac{OB^2}{h_b} + \frac{OC^2}{h_c} \ge 3\sqrt[3]{\frac{OA^2 \cdot OB^2 \cdot OC^2}{h_a h_b h_c}}$$

$$\Leftrightarrow 8R^3 h_a h_b h_c \ge 27\, OA^2 \cdot OB^2 \cdot OC^2.$$

Đẳng thức (tức điều kiện của đầu bài) chỉ xảy ra khi

$$\frac{OA^2}{h_a} = \frac{OB^2}{h_b} = \frac{OC^2}{h_c} \Leftrightarrow \frac{p - a}{p} = \frac{p - b}{p} = \frac{p - c}{p} \Leftrightarrow a = b = c \Leftrightarrow A = B = C = 60^\circ.$$

Vậy tam giác $ABC$ thỏa mãn điều kiện bài ra có các góc bằng nhau và bằng $60^\circ$.

*Nhận xét:* Hầu hết các bạn gửi bài đều có lời giải đúng. Lời giải trên ngắn gọn hơn cả. — **N.M.**

## Bài 7/116

**Đề bài.** Trong tam giác $ABC$ ta dựng đường cao $CH$ và trung tuyến $CL$. Từ $C$ dựng hai nửa đường thẳng $Cx, Cy$ lập tương ứng với $CA, CB$ các góc bằng nhau. Giả sử $M, N$ là chân đường vuông góc hạ tương ứng từ $A$ đến $Cx$, $B$ đến $Cy$. Chứng minh rằng 4 điểm $M, N, H, L$ nằm trên một đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-04-bai7-116.svg' | relative_url }}" alt="Hình minh họa Bài 7/116 — Bốn điểm M, N, H, L cùng thuộc một đường tròn">
</figure>

**Lời giải.** Ta chỉ cần chứng minh ba đường trung trực của các đoạn $HM, HN, HL$ gặp nhau tại một điểm. Giả sử $Cx$ và $Cy$ lập tương ứng với $CA, CB$ các góc bằng nhau và bằng $\alpha$. (Ta bổ sung vào đầu bài các góc này phải ngược hướng nhau và khác $\pi/2$; nếu $\alpha = \pi/2$ thì $M \equiv N \equiv C$, kết luận là hiển nhiên).

Các điểm $C, M, A, H$ nằm trên một đường tròn tâm là điểm giữa $I$ của $CA$; các điểm $C, N, B, H$ nằm trên một đường tròn tâm $J$ là điểm giữa của $CB$. Từ đó suy ra trung trực của $HM$ đi qua $I$, trung trực của $HN$ đi qua $J$ và các trung trực này lập với $AB$ cùng một góc $|\pi/2 - \alpha|$ (ngược hướng nhau). Như vậy nếu gọi $O$ là giao của hai trung trực này thì $\triangle OIJ$ là tam giác cân. Dễ thấy trung trực của $HL$ đồng thời cũng là trung trực của $IJ$, vậy trung trực của $HL$ phải đi qua $O$ (đ.p.cm).

*Nhận xét:* Các bạn *Đỗ Quang Đại* (7K Nguyễn Trãi, Hà Đông), *Đặng Trường Sơn* (8CT ĐHTH, Hà Nội), *Đỗ Hữu Tiến* (9A Hoa Lư, Plâycu), *Nguyễn Đâu* (11/3 Phan Châu Trinh, Đà Nẵng), *Nguyễn Thanh Nhã* (12C7 Lê Hồng Phong, TP. Hồ Chí Minh), *Nguyễn Văn Kỳ Châu* (Qui Nhơn) có lời giải tốt bằng các cách giải khác nhau. — **P.H.**

## Bài 8/116

**Đề bài.** Chứng minh rằng điều kiện cần và đủ để tứ giác $ABCD$ là hình vuông là:

$$4S^2 = a^4 + b^4 + c^4 + d^4$$

trong đó $S$ là diện tích; $a, b, c, d$ là các cạnh tứ giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-04-bai8-116.svg' | relative_url }}" alt="Hình minh họa Bài 8/116 — Tứ giác ABCD chia thành hai tam giác diện tích S1, S2">
</figure>

**Lời giải** *(của Nguyễn Văn Kỳ Châu, 40 Nguyễn Du, Quy Nhơn).* Giả thiết rằng tứ giác $ABCD$ không phải là tứ giác chéo. Khi đó luôn tồn tại ít nhất 1 đường chéo chia tứ giác ra thành hai tam giác với các diện tích là $S_1$ và $S_2$ sao cho $S = S_1 + S_2$. Giả sử đường chéo đó là $AC$. Khi đó:

$$a^4 + b^4 \ge 2a^2 b^2 \ge 2a^2 b^2 \sin^2 B = 8S_1^2.$$

Đẳng thức $a^4 + b^4 = 8S_1^2$ xảy ra khi và chỉ khi $a^2 = b^2$ và $\sin B = 1 \Leftrightarrow a = b$ và $B = \pi/2$.

Tương tự ta có: $c^4 + d^4 \ge 8S_2^2$; dấu đẳng thức xảy ra khi và chỉ khi $c = d$ và $D = \pi/2$.

Suy ra $a^4 + b^4 + c^4 + d^4 \ge 8(S_1^2 + S_2^2)$. Dấu đẳng thức xảy ra $\Leftrightarrow a = b,\ c = d$ và $B = D = \pi/2$.

Mặt khác, $8(S_1^2 + S_2^2) \ge 4(S_1 + S_2)^2 = 4S^2$; dấu đẳng thức xảy ra $\Leftrightarrow S_1 = S_2 \Leftrightarrow ab\sin B = cd\sin D$.

$$\Rightarrow a^4 + b^4 + c^4 + d^4 \ge 4S^2;$$

dấu đẳng thức xảy ra $\Leftrightarrow a = b = c = d,\ B = D = \pi/2$, tức tứ giác $ABCD$ là hình vuông. Bài toán được chứng minh.

*Nhận xét:* Bạn *Lê Nguyên Hải* (12C2 Thạnh Mỹ Tây, TP. Hồ Chí Minh) có cách giải tương tự trên tuy trình bày dưới dạng hơi khác. — **N.M.**

## Bài 9/116

**Đề bài.** Cho hai đường tròn đựng nhau $(O, R)$ và $(I, r)$. Chứng minh rằng nếu có một tam giác $ABC$ vừa nội tiếp đường tròn này vừa ngoại tiếp đường tròn kia thì cũng có vô số tam giác như vậy. Bất cứ điểm nào của đường tròn lớn cũng là một đỉnh và bất cứ dây cung nào của đường tròn lớn tiếp xúc với đường tròn nhỏ cũng là một cạnh của một tam giác như thế.

Trong số những tam giác như vậy, tam giác nào có diện tích lớn nhất, tam giác nào có diện tích nhỏ nhất và tìm các giá trị đó theo $R$ và $r$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-04-bai9-116.svg' | relative_url }}" alt="Hình minh họa Bài 9/116 — Tam giác ABC nội tiếp (O, R) và ngoại tiếp (I, r)">
</figure>

**Lời giải.**

**1)** Giả sử có một tam giác $A_0 B_0 C_0$ vừa nội tiếp đường tròn $(O, R)$ vừa ngoại tiếp đường tròn $(I, r)$. Gọi $d$ là khoảng cách tâm của các đường tròn nội và ngoại tiếp, ta có hệ thức Ơ-le sau đây:

$$d^2 = R^2 - 2Rr \qquad (1)$$

Bây giờ ta chứng minh rằng có vô số tam giác như vậy.

*a)* Lấy một điểm $A$ tùy ý trên đường tròn $(O, R)$; nối $AI$ kéo dài cắt $(O, R)$ tại $J$. Vẽ đường tròn tâm $J$, bán kính $JI$, cắt đường tròn $(O, R)$ tại hai điểm $B, C$. Ta được tam giác $ABC$ thỏa mãn các điều kiện như tam giác $A_0 B_0 C_0$.

Thật vậy, vì $\overparen{JB} = \overparen{JC}$ nên $AJ$ là phân giác trong của góc $BAC$. Lại vì $\triangle JBI$ cân ở $J$ nên ta có:

$$\begin{aligned}
\widehat{JBI} = \widehat{JIB} &\Leftrightarrow \widehat{CBI} + \widehat{CBJ} = \widehat{IBA} + \widehat{BAJ} \\
&\Leftrightarrow \widehat{CBI} = \widehat{IBA} \qquad (\text{vì } \widehat{CBJ} = \widehat{CAJ} = \widehat{BAJ}) \\
&\Leftrightarrow BI \text{ là phân giác trong của góc } ABC.
\end{aligned}$$

Vậy $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Giả sử bán kính đường tròn này $r'$, ta có:

$$d^2 = R^2 - 2Rr' \qquad (2)$$

Đối chiếu $(1)$ và $(2)$, ta được $r' = r$. Điều này chứng tỏ rằng đường tròn $(I, r)$ chính là đường tròn nội tiếp tam giác $ABC$. Ta có đ.p.c.m.

*b)* Từ phần a) hiển nhiên suy ra một dây tùy ý của đường tròn $(O, R)$ tiếp xúc với $(I, r)$ là cạnh của một tam giác thỏa mãn các điều kiện như tam giác $ABC$ (vì qua 1 điểm chỉ có hai đường thẳng tiếp xúc với một đường tròn).

**2)** Ta tính diện tích tam giác $ABC$ theo $R, r$ và $IA = x$. Dễ thấy rằng $\min IA = R - d \le x \le R + d = \max IA$.

Ta có:

$$AI \cdot IJ = R^2 - OI^2 = R^2 - d^2 \qquad (3)$$

Đối chiếu $(1)$ và $(3)$, suy ra:

$$BJ = IJ = \frac{2Rr}{x} \qquad (4)$$

$$AJ = AI + IJ = x + \frac{2Rr}{x} \qquad (5)$$

Ta tính $\cos(A/2)$ bằng hai cách khác nhau. Một mặt:

$$\cos(A/2) = \frac{\sqrt{x^2 - r^2}}{x} \quad \left(\sin(A/2) = \frac{r}{x}\right) \qquad (6)$$

và do đó:

$$\sin A = \frac{2r\sqrt{x^2 - r^2}}{x^2} \qquad (7)$$

Mặt khác, trong tam giác $ABJ$ theo định lý hàm số côsin ta có:

$$\cos(A/2) = \frac{AB^2 + AJ^2 - BJ^2}{2\, AB \cdot AJ} \qquad (8)$$

hay là, thay $BJ, AJ$ bởi các biểu thức $(4)$ và $(5)$, rồi đối chiếu $(6)$ và $(8)$, ta được hệ thức:

$$AB^2 - 2\frac{\sqrt{x^2 - r^2}\,(x^2 + 2Rr)}{x^2}\, AB + x^2 + 4Rr = 0 \qquad (9)$$

Nếu xét tam giác $ACJ$ thay cho tam giác $ABJ$, ta sẽ được các hệ thức tương tự $(8)$ và $(9)$ trong đó chỉ việc thay $AB$ bởi $AC$. Bởi vậy độ dài của các cạnh $AB$ và $AC$ là hai nghiệm của phương trình bậc hai sau đây:

$$z^2 - 2\frac{\sqrt{x^2 - r^2}\,(x^2 + 2Rr)}{x^2}\, z + x^2 + 4Rr = 0 \qquad (10)$$

Và do đó:

$$AB \cdot AC = x^2 + 4Rr \qquad (11)$$

Diện tích $S$ của $\triangle ABC$ được tính theo công thức:

$$S = \frac{1}{2} AB \cdot AC \sin A \qquad (12)$$

Thay giá trị của $\sin A$ và $AB \cdot AC$ từ $(7)$ và $(11)$ vào $(12)$, ta được:

$$S = \sqrt{x^2 - r^2} \cdot \frac{x^2 + 4Rr}{x^2} \cdot r \qquad (13)$$

Ta thay việc tìm cực trị của $S$ bằng việc tìm cực trị của hàm $p(x)$ sau đây:

$$p(x) = \left(1 + \frac{4Rr}{x^2}\right)\sqrt{x^2 - r^2} \qquad (14)$$

Ta có:

$$p'(x) = \left(1 + \frac{4Rr}{x^2}\right)\frac{x}{\sqrt{x^2 - r^2}} - \frac{8Rr\sqrt{x^2 - r^2}}{x^3} = \frac{x^4 - 4Rrx^2 + 8Rr^3}{x^3\sqrt{x^2 - r^2}} \qquad (15)$$

$$p'(x) = 0 \Leftrightarrow x^4 - 4Rrx^2 + 8Rr^3 = 0 \qquad (16)$$

Phương trình trùng phương $(16)$ luôn luôn có hai nghiệm dương $x_m$ và $x_M$. Nếu để ý đến hệ thức Ơ-le $(1)$ thì biểu thức nghiệm của chúng như sau:

$$x_{M,m} = \sqrt{2r(R \mp d)} \qquad (17)$$

Vậy hàm $(14)$ đạt cực trị tại hai giá trị dương $(17)$ của $x$, nằm trong khoảng xác định ($R - d \le x \le R + d$) của hàm đó. Ta có bảng biến thiên sau đây:

| $x$ | $R - d$ | | $\sqrt{2r(R - d)}$ | | $\sqrt{2r(R + d)}$ | | $R + d$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $p'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $p(x)$ | $p_1$ | $\nearrow$ | $p_{\max}$ | $\searrow$ | $p_{\min}$ | $\nearrow$ | $p_2$ |

Nhìn vào bảng, ta thấy trong khoảng $R - d \le x \le R + d$, hàm $p(x)$ đạt cực đại với $x_M = \sqrt{2r(R - d)}$ và đạt cực tiểu với $x_m = \sqrt{2r(R + d)}$.

Sau khi thay các giá trị $(17)$ của $x_M^2$ và $x_m^2$ vào $(14)$, ta tìm được:

$$p(x_M) = p_{\max} = \frac{3R - d}{R - d}\sqrt{R^2 - (r + d)^2} \qquad (18)$$

và:

$$p(x_m) = p_{\min} = \frac{3R + d}{R + d}\sqrt{R^2 - (r - d)^2} \qquad (19)$$

Bây giờ, đặt $\min(x) = x_1 = R - d,\ \max(x) = x_2 = R + d$; thế thì từ $(14)$, sau khi tính toán và rút gọn nhờ hệ thức $(1)$, ta tính được:

$$p_1 = p(x_1) = \frac{3R + d}{R - d}\sqrt{(R - d)^2 - r^2} \qquad (20)$$

và:

$$p_2 = p(x_2) = \frac{3R - d}{R + d}\sqrt{(R + d)^2 - r^2} \qquad (21)$$

Để ý thêm rằng hệ thức Ơ-le $(1)$ tương đương với hệ thức sau đây (mà ta có thể chứng minh một cách dễ dàng):

$$\frac{\sqrt{R - r - d}}{R - d} = \frac{\sqrt{R - r + d}}{R + d}.$$

Từ đó suy ra:

$$p(x_1 = R - d) = p(x_m = \sqrt{2r(R + d)}) = p_1,$$

$$p(x_2 = R + d) = p(x_M = \sqrt{2r(R - d)}) = p_2.$$

Ta đi đến kết luận sau đây: Trong số những tam giác $ABC$ thỏa mãn các điều kiện của bài toán, tam giác có diện tích nhỏ nhất (lớn nhất) là tam giác có một trong các đỉnh của nó cách tâm $I$ của đường tròn nội tiếp một khoảng nhỏ nhất $x_1 = R - d$ (lớn nhất $x_2 = R + d$) hoặc một khoảng bằng $x_m = \sqrt{2r(R + d)}$ ($x_M = \sqrt{2r(R - d)}$).

Tuy nhiên, có thể chứng minh rằng khi một đỉnh của tam giác $ABC$ cách $I$ một khoảng bằng $x_1 = R - d$ (hoặc $x_2 = R + d$) thì hai đỉnh kia cách $I$ một khoảng bằng $x_m = \sqrt{2r(R + d)}$ (hoặc $x_M = \sqrt{2r(R - d)}$) và tam giác đó là cân, nhận đường thẳng $OI$ nối các tâm đường tròn nội ngoại tiếp làm trục đối xứng.

Thật vậy, chẳng hạn tam giác $ABC$ có đỉnh $A$ tại một trong hai đầu mút của đường kính đi qua $I$ của đường tròn $(O, R)$, và $IA = x_1 = x_{\min} = R - d$. Tam giác $ABC$ cân ở $A$, có đáy $BC$ tiếp xúc với đường tròn $(I, r)$ tại điểm $H$ và ta có chiều cao $AH$ bằng

$$AH = (AI - r) + 2r = x_1 + r = R - d + r = R - (d - r).$$

Dễ thấy rằng:

$$BH^2 = CH^2 = AH \cdot (2R - AH) = (R - d + r)(R + d - r) = R^2 - (r - d)^2.$$

Từ đó và nhờ hệ thức $(1)$, suy ra:

$$IB^2 = IC^2 = BH^2 + IH^2 = R^2 - (r - d)^2 + r^2 = 2r(R + d) = x_m^2,$$

nghĩa là, nếu $IA = x_1$ thì $IB = IC = x_m$. Cũng chứng minh tương tự, nếu $IA = x_2$ thì $IB = IC = x_M$.

Do đó, cuối cùng ta đi đến kết luận như sau: *Trong số những tam giác vừa nội tiếp đường tròn $(O, R)$ vừa ngoại tiếp đường tròn $(I, r)$, tam giác có diện tích nhỏ nhất (lớn nhất) là tam giác cân nhận đường thẳng $OI$ làm trục đối xứng. Đỉnh của tam giác cân này cách tâm $I$ của đường tròn nội tiếp một khoảng nhỏ nhất (lớn nhất) bằng $R - d$ (bằng $R + d$). Giá trị nhỏ nhất và lớn nhất của diện tích được tính theo $R$ và $r$ như sau:*

$$S_{\min} = r p_{\min} = \frac{r(3R + d)}{R + d}\sqrt{R^2 - (r - d)^2},$$

$$S_{\max} = r p_{\max} = \frac{r(3R - d)}{R - d}\sqrt{R^2 - (r + d)^2}$$

*(trong đó $d^2 = R^2 - 2Rr$).*

*Nhận xét:* Không có bạn nào giải bài toán được hoàn toàn chặt chẽ, chính xác cả (do thiếu nhận xét ở phần biện luận). Bạn *Nguyễn Thanh Nhã* (lớp 12CT trường Lê Hồng Phong, TP. Hồ Chí Minh) có lời giải tương đối tốt, nhưng vẫn thiếu chặt chẽ.

## Bài 10/116

**Đề bài.** Cho một nửa đường tròn đường kính $AB = 2R$; $C$ là một điểm trên nửa đường tròn đó. Vẽ hai đường tròn nội tiếp hai hình viên phân $AOC$ và $OCB$, hai đường tròn này tiếp xúc với $AB$ tại $M$ và $N$. Hãy chứng minh rằng:

$$MN \ge 2R(\sqrt{2} - 1). \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-04-bai10-116.svg' | relative_url }}" alt="Hình minh họa Bài 10/116 — Hai đường tròn nội tiếp hai hình quạt AOC và OCB">
</figure>

**Lời giải.** Gọi $O$ là tâm của nửa đường tròn đường kính $AB = 2R$; $O_1, O_2$ và $r_1, r_2$ theo thứ tự là tâm và bán kính hai đường tròn nội tiếp hai hình quạt $AOC$ và $COB$.

Đặt $\widehat{COB} = 2\alpha$ ($0 < 2\alpha \le 90^\circ$), thì $\widehat{O_2 ON} = \widehat{OO_1 M} = \alpha$. Ta có:

$$r_1 = (R - r_1)\cos\alpha, \qquad r_2 = (R - r_2)\sin\alpha.$$

Từ đó suy ra:

$$r_1 = \frac{R\cos\alpha}{1 + \cos\alpha}, \qquad r_2 = \frac{R\sin\alpha}{1 + \sin\alpha} \qquad (1)$$

Mặt khác, lại có:

$$MO = r_1 \tan\alpha \quad \text{và} \quad NO = r_2 \cot\alpha \qquad (2)$$

Từ $(1)$ và $(2)$, ta được:

$$MN = MO + ON = R\left(\frac{\sin\alpha}{1 + \cos\alpha} + \frac{\cos\alpha}{1 + \sin\alpha}\right) \qquad (3)$$

Xét hàm số $y = f(x) = \dfrac{\sin x}{1 + \cos x} + \dfrac{\cos x}{1 + \sin x}$ ($0 < x \le \pi/4$):

$$y' = f'(x) = \frac{\sin x - \cos x}{(1 + \cos x)(1 + \sin x)}.$$

Với $x = \pi/4$ thì $y' = f'(x) = 0$. Với $0 < x < \pi/4$ thì $y' < 0$. Vậy $y = f(x)$ là một hàm số giảm trên $(0, \pi/4)$.

Do đó, hàm số đạt giá trị cực tiểu tại $x = \pi/4$ và

$$MN_{\min} = R\left[\frac{\sin(\pi/4)}{1 + \cos(\pi/4)} + \frac{\cos(\pi/4)}{1 + \sin(\pi/4)}\right] = 2R(\sqrt{2} - 1).$$

Vậy ta có $MN \ge 2R(\sqrt{2} - 1)$ (đ.p.c.m).

Sau đây là vài cách giải khác, không dùng đạo hàm:

- **Cách của bạn Nguyễn Văn Kỳ Châu (Qui Nhơn):** Sau khi đưa tới biểu thức $(3)$ như trên, tiếp tục biến đổi và rút gọn, đi tới biểu thức sau đây:

$$MN = R\left(\frac{\sin\alpha}{1 + \cos\alpha} + \frac{\cos\alpha}{1 + \sin\alpha}\right) = \frac{2R}{1 + \sin\alpha + \cos\alpha} \qquad (4)$$

Dễ dàng chứng minh rằng với mọi $\alpha$ thì

$$\sin\alpha + \cos\alpha \le \sqrt{2} \qquad (5)$$

Từ $(5)$ suy ra $1 + \sin\alpha + \cos\alpha \le \sqrt{2} + 1 = \dfrac{1}{\sqrt{2} - 1}$. Từ đó suy ra $(*)$.

- **Cách của bạn Nguyễn Thanh Nhã (12CT Lê Hồng Phong, TP. Hồ Chí Minh):** Đặt $OM = x,\ ON = y,\ \widehat{NOO_2} = \alpha,\ \widehat{MOO_1} = \beta$, ta có $\alpha + \beta = \pi/2$.

Trong tam giác $OMO_1$ vuông ở $M$, ta có:

$$OM^2 = OO_1^2 - O_1 M^2 = (R - O_1 M)^2 - O_1 M^2 = R^2 - 2R \cdot OM \tan\beta,$$

hay là $\tan\beta = \dfrac{R^2 - x^2}{2Rx}$; tương tự $\tan\alpha = \dfrac{R^2 - y^2}{2Ry}$.

Mặt khác, $\alpha + \beta = \pi/2$, nên ta có:

$$\begin{aligned}
\frac{R^2 - x^2}{2Rx} &= \frac{2Ry}{R^2 - y^2} \\
\Leftrightarrow (R^2 - x^2)(R^2 - y^2) &= 4R^2 xy \\
\Leftrightarrow R^4 - (x^2 + y^2 + 4xy)R^2 + x^2 y^2 &= 0 \\
\Leftrightarrow (R^2 - xy)^2 - R^2(x + y)^2 &= 0 \\
\Leftrightarrow R^2 - xy &= R(x + y) \\
\Leftrightarrow R(x + y) + xy - R^2 &= 0 \qquad (x, y \le R).
\end{aligned}$$

Đặt $x + y = t$ thì $xy \le t^2/4$. Do đó:

$$0 \le Rt + \frac{t^2}{4} - R^2 \Leftrightarrow 0 \le t^2 + 4Rt - 4R^2$$

$$\Leftrightarrow (t + 2R + 2R\sqrt{2})(t + 2R - 2R\sqrt{2}) \ge 0 \Leftrightarrow t + 2R - 2R\sqrt{2} \ge 0$$

$$\Leftrightarrow t \ge 2R(\sqrt{2} - 1), \quad \text{hay } MN = t \ge 2R(\sqrt{2} - 1) \text{ (đ.p.c.m).}$$

Dấu đẳng thức xảy ra khi và chỉ khi $x = y$, nghĩa là $C$ là trung điểm của cung $AB$.

*— Nguyễn Đăng Phất*
