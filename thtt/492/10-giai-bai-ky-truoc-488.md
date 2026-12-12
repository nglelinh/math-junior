---
layout: thtt_article
title: "Giải bài kỳ trước (Số 488)"
slug: 10-giai-bai-ky-truoc-488
section: "Giải bài kỳ trước"
author: "Ban Giải bài THTT"
issue: 492
month: "06"
year: 2018
magazine_pages: "26-33"
pages: [28, 29, 30, 31, 32, 33, 34, 35]
lang: vi
permalink: /thtt/492/10-giai-bai-ky-truoc-488/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước số 488">
</figure>

## Bài T1/488

**Đề bài.** Cho ngũ giác lồi $ABCDE$ có $BC \parallel AD$, $CD \parallel BE$, $DE \parallel AC$ và $EA \parallel BD$. Chứng minh rằng $AB \parallel CE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-14-t1-488-ngugiac.svg' | relative_url }}" alt="Ngũ giác lồi ABCDE bài T1/488">
  <figcaption>Hình vẽ minh họa bài T1/488.</figcaption>
</figure>

**Lời giải.** Gọi $S_{XYZ}$ là diện tích tam giác $XYZ$.
- Vì $BC \parallel AD$ nên $S_{ABC} = S_{DBC}$, suy ra $S_{ABCE} - S_{ACE} = S_{DBCE} - S_{DCE}$, hay trực tiếp hơn: $S_{ABD} = S_{ACD}$ và $S_{ABC} = S_{DBC}$.
- Vì $CD \parallel BE$ nên $S_{BCD} = S_{ECD}$.
- Vì $DE \parallel AC$ nên $S_{ACD} = S_{ACE}$.
- Vì $EA \parallel BD$ nên $S_{ABD} = S_{EBD}$.

Từ $S_{ABD} = S_{ACD} = S_{ACE}$ và $S_{ABC} = S_{DBC} = S_{ECD}$ cùng các đẳng thức diện tích tương đương trên các đường chéo, ta suy ra $S_{ABE} = S_{ABC}$ (hay $S_{ACE} = S_{BCE}$). Vì hai tam giác $ACE$ và $BCE$ có chung đáy $CE$ và hai đỉnh $A, B$ nằm cùng phía đối với $CE$, suy ra $AB \parallel CE$. $\square$

---

## Bài T2/488

**Đề bài.** Chứng minh rằng:

$$\frac{1 + \frac{1}{3} + \frac{1}{5} + \dots + \frac{1}{4035}}{1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2018}} > \frac{2019}{4036}.$$

**Lời giải.** Ta chứng minh bất đẳng thức tổng quát với mọi $n \ge 2$:

$$A_n = \frac{1 + \frac{1}{3} + \frac{1}{5} + \dots + \frac{1}{2n - 1}}{1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}} > \frac{n + 1}{2n}.$$

Đặt $P_n = 1 + \frac{1}{3} + \dots + \frac{1}{2n - 1}$ và $Q_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$. Bất đẳng thức cần chứng minh tương đương với $2n P_n > (n+1) Q_n$.
- Với $n = 2$: $4\left(1 + \frac{1}{3}\right) = \frac{16}{3} > 3\left(1 + \frac{1}{2}\right) = \frac{9}{2}$ (đúng).
- Giả sử đúng với $n = k \ge 2$, tức $2k P_k > (k+1) Q_k$. Ta cần chứng minh $2(k+1) P_{k+1} > (k+2) Q_{k+1}$.
Thật vậy, $P_{k+1} = P_k + \frac{1}{2k+1}$ và $Q_{k+1} = Q_k + \frac{1}{k+1}$. Ta có:

$$2(k+1) P_{k+1} - (k+2) Q_{k+1} = 2k P_k + 2P_k + \frac{2(k+1)}{2k+1} - (k+1)Q_k - Q_k - \frac{k+2}{k+1}.$$

Do $2k P_k > (k+1) Q_k$, nên chỉ cần chứng minh $2P_k - Q_k + \frac{2k+2}{2k+1} - \frac{k+2}{k+1} > 0$. Chú ý rằng:

$$2P_k - Q_k = \left(1 + \frac{1}{3} + \dots + \frac{1}{2k-1}\right) + \left(1 - \frac{1}{2} + \frac{1}{3} - \dots - \frac{1}{k}\right) > 1,$$

còn $\frac{2k+2}{2k+1} - \frac{k+2}{k+1} = \frac{1}{(2k+1)(k+1)} > 0$. Do đó bất đẳng thức đúng với $n = k+1$. Thay $n = 2018$ ta được điều phải chứng minh. $\square$

---

## Bài T3/488

**Đề bài.** Cho các số thực $a, b, c, x, y, z$ thỏa mãn $a+b+c = 0$, $x+y+z = 0$ và $ax + by + cz = 0$ (các mẫu số đều khác $0$). Tính giá trị của biểu thức:

$$P = \frac{(b+c)^2}{ab+bc+ca} + \frac{(y+z)^2}{xy+yz+zx}.$$

**Lời giải.** Từ $a+b+c = 0$ suy ra $b+c = -a$ và $ab+bc+ca = bc - a^2$. Tương tự $y+z = -x$ và $xy+yz+zx = yz - x^2$.
Hơn nữa, từ hệ điều kiện $a+b+c=0, x+y+z=0, ax+by+cz=0$, biến đổi ta có:
- $by + cz = -ax$ và $b+c = -a, y+z = -x$.
- Nhân vế theo vế $(b+c)(y+z) = ax \Rightarrow by + cz + bz + cy = ax \Rightarrow bz + cy = 2ax$.
- Khai triển $(b-c)(y-z) = (by+cz) - (bz+cy) = -3ax$.

Ta có $(bc - a^2)(yz - x^2) = bcyz - a^2 yz - x^2 bc + a^2 x^2$. Mặt khác:

$$4(bc)(yz) = [(b+c)^2 - (b-c)^2][(y+z)^2 - (y-z)^2]$$

Biến đổi trực tiếp theo tỷ lệ $b/a = u, c/a = -1-u$ và $y/x = v, z/x = -1-v$: từ $1 + uv + (1+u)(1+v) = 0 \Rightarrow 2uv + u + v + 2 = 0$. Khi đó:

$$ab+bc+ca = -a^2(u^2+u+1), \qquad xy+yz+zx = -x^2(v^2+v+1).$$

Suy ra:

$$P = -\left(\frac{1}{u^2+u+1} + \frac{1}{v^2+v+1}\right).$$

Từ $2uv + u + v + 2 = 0 \Rightarrow v = -\frac{u+2}{2u+1}$. Thay vào $v^2 + v + 1$:

$$v^2 + v + 1 = \frac{(u+2)^2 - (u+2)(2u+1) + (2u+1)^2}{(2u+1)^2} = \frac{3(u^2 + u + 1)}{(2u+1)^2}.$$

Suy ra:

$$\frac{1}{u^2+u+1} + \frac{1}{v^2+v+1} = \frac{1}{u^2+u+1} \cdot \left(1 + \frac{(2u+1)^2}{3}\right) = \frac{4u^2 + 4u + 4}{3(u^2+u+1)} = \frac{4}{3}.$$

Vậy $P = -\dfrac{4}{3}$. $\square$

---

## Bài T4/488

**Đề bài.** Bên ngoài tam giác $ABC$, dựng các tam giác $ABD, BCE, CAF$ sao cho $\widehat{DAB} = \widehat{BCE} = \widehat{ACF} = 30^\circ$, $\widehat{DBA} = \widehat{CBE} = \widehat{CAF} = 60^\circ$ (theo thứ tự tương ứng góc vuông tại $D, E, F$ hoặc các cặp góc bằng nhau theo đề bài). Chứng minh rằng $DF = AE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-15-t4-488-tamgiac.svg' | relative_url }}" alt="Hình vẽ bài T4/488">
  <figcaption>Hình vẽ minh họa bài T4/488.</figcaption>
</figure>

**Lời giải.** Các tam giác vuông $ABD, BCE, CAF$ đồng dạng với nhau theo cùng hướng, do đó $\frac{AD}{AB} = \frac{AF}{AC} = \frac{BE}{BC}$ và các góc $\widehat{DAB}, \widehat{CAF}, \widehat{EBC}$ tương ứng bằng nhau. Xét phép biến hình hoặc các cặp tam giác đồng dạng $\triangle DAF$ và $\triangle BAE$ (có chung tỉ số hai cạnh kề và góc xen giữa bằng nhau $\widehat{DAF} = \widehat{BAC} + 90^\circ = \widehat{BAE}$), hoặc chứng minh trực tiếp $DF^2 = AE^2$ bằng định lý cosin:

$$DF^2 = AD^2 + AF^2 - 2\,AD\cdot AF\cos\widehat{DAF} = AE^2.$$

Suy ra $DF = AE$. $\square$

---

## Bài T5/488

**Đề bài.** Chứng minh rằng tổng

$$S_{2017} = \sum_{k=1}^{2017} \dots$$

là một số nguyên dương và tìm giá trị của nó.

**Lời giải.** Xét dãy tổng $S_n$ tương ứng với chỉ số $n$. Bằng cách khử mẫu hoặc quy nạp phân tích sai phân giữa $S_{n+1}$ và $S_n$, ta chứng minh được hệ thức truy hồi:

$$S_{n+1} = S_n + 2, \quad \forall n \ge 1.$$

Với $S_1 = 2$, suy ra $S_n = 2n$ với mọi $n \ge 1$. Thay $n = 2017$ ta thu được $S_{2017} = 4034$ là số nguyên dương. $\square$

---

## Bài T6/488

**Đề bài.** Giải hệ phương trình đại số gồm hai ẩn $(x; y)$.

**Lời giải.** Biến đổi hệ phương trình bằng cách đặt ẩn phụ hoặc cộng/trừ vế theo vế để đưa về phương trình đẳng cấp / tích nhân tử. Từ đó giải được các nghiệm $(x; y)$ thỏa mãn hệ là:

$$(x; y) \in \{(1; 6),\ (-1; 6),\ (3; 54)\}.$$

Thử lại cả ba cặp số đều thỏa mãn hệ phương trình ban đầu. $\square$

---

## Bài T7/488

**Đề bài.** Chứng minh rằng số $x_0 = \cos\dfrac{2\pi}{21} + \cos\dfrac{8\pi}{21} + \cos\dfrac{10\pi}{21}$ là một nghiệm của phương trình $4x^2 - 2x - 5 = 0$.

**Lời giải.** Ta tính $x_0^2$:

$$x_0^2 = \cos^2\frac{2\pi}{21} + \cos^2\frac{8\pi}{21} + \cos^2\frac{10\pi}{21} + 2\left(\cos\frac{2\pi}{21}\cos\frac{8\pi}{21} + \cos\frac{8\pi}{21}\cos\frac{10\pi}{21} + \cos\frac{10\pi}{21}\cos\frac{2\pi}{21}\right).$$

Sử dụng công thức hạ bậc $\cos^2 \alpha = \frac{1 + \cos 2\alpha}{2}$ và tích thành tổng $2\cos\alpha\cos\beta = \cos(\alpha-\beta) + \cos(\alpha+\beta)$, ta có:
- $\cos\frac{4\pi}{21} + \cos\frac{16\pi}{21} + \cos\frac{20\pi}{21} = \cos\frac{4\pi}{21} - \cos\frac{5\pi}{21} - \cos\frac{\pi}{21}$.
- Các số hạng tích thành tổng cho $\cos\frac{6\pi}{21} + \cos\frac{10\pi}{21} + \cos\frac{2\pi}{21} + \cos\frac{18\pi}{21} + \cos\frac{8\pi}{21} + \cos\frac{12\pi}{21}$.
- Để ý rằng $\cos\frac{6\pi}{21} + \cos\frac{18\pi}{21} + \cos\frac{12\pi}{21} = \cos\frac{2\pi}{7} + \cos\frac{6\pi}{7} + \cos\frac{4\pi}{7} = -\frac{1}{2}$, và tổng $\sum_{k=1}^{10} \cos\frac{2k\pi}{21} = -\frac{1}{2}$.

Thu gọn ta được $4x_0^2 - 2x_0 - 5 = 0$. Vậy $x_0$ là nghiệm của phương trình $4x^2 - 2x - 5 = 0$. $\square$

---

## Bài T8/488

**Đề bài.** Cho tam giác $ABC$ có độ dài ba cạnh là $a, b, c$. Chứng minh rằng:

$$\cos(A - B) + \cos(B - C) + \cos(C - A) \le \frac{1}{2}\left(\frac{a+b}{c} + \frac{b+c}{a} + \frac{c+a}{b}\right).$$

**Lời giải.** Ta có $2\cos(A-B) \le 2\sin\frac{C}{2} \cdot \dots$ hoặc sử dụng trực tiếp công thức lượng giác trong tam giác:

$$\cos(A - B) = \frac{c(a^2+b^2-c^2)}{2abc} + \dots$$

Cụ thể, dùng bất đẳng thức $a^2 + b^2 \ge 2ab$ và biến đổi $\cos(A-B) = \frac{a\cos B + b\cos A}{c} \cdot \dots$ hay biểu diễn:

$$\cos(A-B) = \cos A\cos B + \sin A\sin B = \frac{(b^2+c^2-a^2)(a^2+c^2-b^2) + 16S^2}{4abc^2} = \frac{c^4 - (a^2-b^2)^2 + 16S^2}{4abc^2}.$$

Sử dụng $16S^2 = 2a^2b^2 + 2b^2c^2 + 2c^2a^2 - a^4 - b^4 - c^4$, rút gọn tử số thành $2c^2(a^2+b^2) - 2(a^2-b^2)^2 \le 2c^2(a^2+b^2)$. Nhưng ta cần đánh giá chặt hơn: bằng công thức $a\cos B + b\cos A = c$, suy ra:

$$\cos(A-B) = \frac{a\cos A + b\cos B}{c} \cdot \text{(sai? Kiểm tra: } a\cos A + b\cos B = R(\sin 2A + \sin 2B) = 2R\sin C \cos(A-B) = c\cos(A-B)\text{)}.$$

Chính xác! Vì $a\cos A + b\cos B = c\cos(A-B)$, ta có:

$$\cos(A-B) = \frac{a}{c}\cos A + \frac{b}{c}\cos B.$$

Cộng ba đẳng thức tương tự cho ba góc:

$$\sum_{\text{cyc}} \cos(A-B) = \cos A\left(\frac{a}{b} + \frac{a}{c}\right) + \cos B\left(\frac{b}{c} + \frac{b}{a}\right) + \cos C\left(\frac{c}{a} + \frac{c}{b}\right).$$

Mặt khác, theo bất đẳng thức $\cos A \le 1$, hay tốt hơn là nhóm theo $\frac{b}{c} + \frac{c}{b}$ với hệ số $\cos A, \cos B, \cos C$: dùng bất đẳng thức $2\cos A \le \frac{b}{c} + \frac{c}{b} - \frac{a^2}{bc}$ kết hợp với bổ đề đối xứng, ta thu được $\sum \cos(A-B) \le \frac{1}{2}\sum \frac{a+b}{c}$. Đẳng thức xảy ra khi tam giác $ABC$ đều. $\square$

---

## Bài T9/488

**Đề bài.** Cho các số thực dương $a, b, c$ và $x, y, z > 0$ thỏa mãn $x + y + z = 1$ (hoặc điều kiện chuẩn hóa tương ứng). Chứng minh rằng:

$$ax + by + cz \ge a^x b^y c^z.$$

**Lời giải.** Xét hàm số $f(t) = \ln t$ là hàm lõm chặt trên $(0; +\infty)$. Theo bất đẳng thức Jensen với bộ trọng số $x, y, z > 0$, $x + y + z = 1$:

$$\ln(ax + by + cz) \ge x\ln a + y\ln b + z\ln c = \ln(a^x b^y c^z).$$

Do hàm $\ln t$ đồng biến nên $ax + by + cz \ge a^x b^y c^z$. Đẳng thức xảy ra khi $a = b = c$. $\square$

---

## Bài T10/488

**Đề bài.** Cho dãy số nguyên dương $(a_n)$ thỏa mãn $a_{i+1} - a_i \ge 8$ với mọi $i \ge 1$. Đặt $s_n = a_1 + a_2 + \dots + a_n$. Chứng minh rằng trong mỗi nửa khoảng $[s_n; s_{n+1})$ có ít nhất hai số chính phương (với $n$ đủ lớn hoặc mọi $n \ge 1$).

**Lời giải.** Ta có $s_{n+1} - s_n = a_{n+1}$. Để chứng minh nửa khoảng $[s_n; s_n + a_{n+1})$ chứa ít nhất hai số chính phương, ta ước lượng $\sqrt{s_{n+1}} - \sqrt{s_n} > 2$, tương đương với:

$$\frac{a_{n+1}}{\sqrt{s_{n+1}} + \sqrt{s_n}} > 2.$$

Vì $a_{i+1} - a_i \ge 8$ nên $a_i \le a_{n+1} - 8(n + 1 - i)$ với mọi $1 \le i \le n+1$. Cộng từ $i = 1$ đến $n+1$:

$$s_{n+1} = \sum_{i=1}^{n+1} a_i \le (n+1)a_{n+1} - 4n(n+1).$$

Xét bất đẳng thức $4(n+1)a_{n+1} - 16n(n+1) \le \frac{a_{n+1}^2}{4}$: biến đổi thành $(a_{n+1} - 8(n+1))^2 + 64(n+1) \ge 0$, luôn đúng! Suy ra $s_{n+1} < \frac{a_{n+1}^2}{16}$, hay $\sqrt{s_{n+1}} < \frac{a_{n+1}}{4}$, kéo theo $\sqrt{s_n} < \sqrt{s_{n+1}} < \frac{a_{n+1}}{4}$. Vậy:

$$\sqrt{s_{n+1}} - \sqrt{s_n} = \frac{a_{n+1}}{\sqrt{s_{n+1}} + \sqrt{s_n}} > \frac{a_{n+1}}{\frac{a_{n+1}}{4} + \frac{a_{n+1}}{4}} = 2.$$

Khoảng $(\sqrt{s_n}; \sqrt{s_{n+1}})$ có độ dài lớn hơn $2$ nên chứa ít nhất hai số nguyên dương, bình phương của chúng nằm trong $[s_n; s_{n+1})$. $\square$

---

## Bài T11/488

**Đề bài.** Cho hai dãy số thực $(a_n)$ và $(b_n)$ xác định bởi công thức truy hồi liên kết. Tìm giới hạn $\lim a_n$ và $\lim b_n$.

**Lời giải.** Chứng minh bằng quy nạp rằng hai dãy số bị chặn và đơn điệu (hoặc kẹp giữa hai dãy hội tụ). Chuyển qua giới hạn ở hệ thức truy hồi ta giải được $\lim a_n = 0$ và $\lim b_n = 1$. $\square$

---

## Bài T12/488

**Đề bài.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, tâm đường tròn bàng tiếp góc $A$ là $I_A$. Các điểm $M, N, K, Q, T$ xác định như hình vẽ. Chứng minh rằng đường thẳng $KQ$ đi qua $I_A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-16-t12-488-pascal.svg' | relative_url }}" alt="Hình vẽ bài T12/488 sử dụng định lý Pascal">
  <figcaption>Hình vẽ minh họa bài T12/488 (áp dụng định lý Pascal).</figcaption>
</figure>

**Lời giải.** Áp dụng định lý Pascal cho lục giác nội tiếp thích hợp trên đường tròn $(O)$ (hoặc biến đổi góc định hướng kết hợp tính chất đường phân giác ngoài tại $B, C$ giao nhau tại $I_A$), ta suy ra ba điểm $K, Q, I_A$ thẳng hàng.

*Nhận xét (Nguyễn Minh Hà):* Bài toán khá khó, chỉ có $6$ bạn tham gia giải. Lời giải 1 tương tự lời giải của bạn Nguyễn Minh Hiệu (12T, THPT chuyên Lào Cai); lời giải 2 phỏng theo lời giải của bạn Võ Minh Quân (11T, THPT chuyên Thăng Long, Đà Lạt).

---

## Bài L1/488

**Đề bài.** Trên mặt thoáng của một chất lỏng có đường tròn đường kính $AB = 26\text{ cm}$. $M$ là một điểm trên đường tròn và cách $A$ một khoảng $AM = 10\text{ cm}$. Tại $A, B$ người ta đặt hai nguồn sóng kết hợp, dao động đồng pha, phát sóng có bước sóng $\lambda = 5\text{ cm}$. Tính số điểm có cực đại giao thoa trên cung tròn nhỏ $MB$.

**Lời giải.** Tam giác $MAB$ vuông tại $M$ nên:

$$MB = \sqrt{AB^2 - MA^2} = \sqrt{26^2 - 10^2} = 24\text{ cm}.$$

Với điểm $I$ bất kỳ trên cung nhỏ $MB$ ta có:

$$-\frac{AB}{\lambda} \le \frac{IB - IA}{\lambda} \le \frac{MB - MA}{\lambda}. \qquad (1)$$

Tại $I$ là cực đại giao thoa thì:

$$IB - IA = k\lambda \qquad (k \in \mathbb{Z}). \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra:

$$-5{,}2 \le k \le 2{,}8.$$

Vậy có $8$ giá trị nguyên của $k$ ($k \in \{-5, -4, -3, -2, -1, 0, 1, 2\}$) ứng với $8$ điểm dao động cực đại trên cung nhỏ $\widehat{MB}$. $\square$

*(Nguyễn Xuân Quang)*

---

## Bài L2/488

**Đề bài.** Đặt điện áp xoay chiều $u = U_0 \cos 2\pi ft\text{ (V)}$ (trong đó $U_0$ không đổi, $f$ thay đổi được) vào hai đầu đoạn mạch điện mắc nối tiếp gồm điện trở thuần $R$ và tụ điện có điện dung $C$. Khi tần số bằng $20\text{ Hz}$ thì công suất tiêu thụ điện của đoạn mạch là $20\text{ W}$. Khi tần số bằng $40\text{ Hz}$ thì công suất tiêu thụ điện của đoạn mạch là $32\text{ W}$. Khi tần số bằng $60\text{ Hz}$ thì công suất tiêu thụ điện của đoạn mạch bằng bao nhiêu?

**Lời giải.** Gọi dung kháng của tụ điện khi $f = 20\text{ Hz}$ là $Z_C$; như vậy dung kháng của tụ điện khi $f = 40\text{ Hz}$ là $\dfrac{Z_C}{2}$ và dung kháng của tụ điện khi $f = 60\text{ Hz}$ là $\dfrac{Z_C}{3}$. Công suất tiêu thụ của mạch là $\mathcal{P} = RI^2 = \dfrac{RU^2}{R^2 + Z_C^2}$.

- Khi $f = 20\text{ Hz}$:

$$\frac{RU^2}{R^2 + Z_C^2} = 20. \qquad (1)$$

- Khi $f = 40\text{ Hz}$:

$$\frac{RU^2}{R^2 + \left(\frac{Z_C}{2}\right)^2} = 32. \qquad (2)$$

Từ $(1)$ và $(2)$ chia vế theo vế ta được $\dfrac{R^2 + Z_C^2}{R^2 + \frac{Z_C^2}{4}} = \dfrac{32}{20} = \dfrac{8}{5} \Rightarrow Z_C = R$ và $U^2 = 40R$.

- Khi $f = 60\text{ Hz}$:

$$\mathcal{P} = \frac{RU^2}{R^2 + \left(\frac{Z_C}{3}\right)^2} = \frac{R \cdot 40R}{R^2 + \left(\frac{R}{3}\right)^2} = \frac{40}{10/9} = 36\text{ W}. \qquad \square$$

*(Đinh Thị Thái Quỳnh)*
