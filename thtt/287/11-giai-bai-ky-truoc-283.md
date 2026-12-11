---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 283)"
slug: "11-giai-bai-ky-truoc-283"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 287
month: "05"
year: 2001
magazine_pages: "14–20"
pages: "14–20"
lang: vi
permalink: /thtt/287/11-giai-bai-ky-truoc-283/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/photos/banner-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/283

*Chứng minh rằng với mỗi số nguyên dương $n$ thì số $(3^n + n^3)(3^n \cdot n^3 + 1)$ hoặc chia hết cho $49$ hoặc không chia hết cho $7$.*

**Lời giải.** *(của Lê Đình Huy, 8A, THCS Nguyễn Trãi, Nam Sách, Hải Dương và Nguyễn Đình Khuông, 8A1, THCS Ngô Tất Tố, Phú Nhuận, Tp. Hồ Chí Minh)*

Đặt $A = (3^n + n^3)(3^n n^3 + 1)$ ta có:
- Với $n \vdots 7$ thì $(3^n + n^3)$ và $(3^n n^3 + 1)$ đều không chia hết cho $7$. Vậy $A \not\vdots 7$.
- Với $n \not\vdots 7$. Theo định lí Phecma nhỏ ta có:
$$n^6 - 1 = (n^3 - 1)(n^3 + 1) \vdots 7. \qquad (1)$$
Xét:
$$(3^n n^3 + 1) - (3^n + n^3) = (3^n - 1)(n^3 - 1), \qquad (2)$$
$$(3^n n^3 + 1) + (3^n + n^3) = (3^n + 1)(n^3 + 1). \qquad (3)$$

Vì $7$ là số nguyên tố nên từ $(1)$ có hoặc $(n^3 - 1) \vdots 7$ hoặc $(n^3 + 1) \vdots 7$. Xét $2$ trường hợp:
- Giả sử $(n^3 - 1) \vdots 7$. Nếu $(3^n n^3 + 1) \vdots 7$ thì từ $(2)$ suy ra $(3^n + n^3) \vdots 7$ và $A \vdots 49$. Nếu $(3^n n^3 + 1) \not\vdots 7$ thì từ $(2)$ suy ra $(3^n + n^3) \not\vdots 7$ và $A \not\vdots 7$.
- Giả sử $(n^3 + 1) \vdots 7$. Nếu $(3^n n^3 + 1) \vdots 7$ thì từ $(3)$ suy ra $(3^n + n^3) \vdots 7$ và $A \vdots 49$. Nếu $(3^n n^3 + 1) \not\vdots 7$ thì từ $(3)$ suy ra $(3^n + n^3) \not\vdots 7$ và $A \not\vdots 7$.

Tóm lại ta có $A = (3^n + n^3)(3^n n^3 + 1)$ hoặc chia hết cho $49$ hoặc không chia hết cho $7$.

*Nhận xét:* Có rất nhiều bạn giải đúng bài này (tiêu biểu từ Yên Bái, Phú Thọ, Vĩnh Phúc, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An). — **TỐ NGUYÊN**

## Bài T2/283

*Tính giá trị biểu thức $\sqrt{x(4 - y)(4 - z)} + \sqrt{y(4 - z)(4 - x)} + \sqrt{z(4 - x)(4 - y)} - \sqrt{xyz}$, trong đó $x, y, z$ là các số dương thỏa mãn $x + y + z + \sqrt{xyz} = 4$.*

**Lời giải.** *(của hầu hết các bạn)*

Từ giả thiết ban đầu ta có $4(x + y + z) + 4\sqrt{xyz} = 16$ và do đó:
$$\begin{aligned}
\sqrt{x(4 - y)(4 - z)} &= \sqrt{x(16 - 4y - 4z + yz)} \\
&= \sqrt{x(yz + 4\sqrt{xyz} + 4x)} = \sqrt{x}\sqrt{(\sqrt{yz} + 2\sqrt{x})^2} = 2x + \sqrt{xyz}.
\end{aligned}$$
Tương tự ta có:
$$\sqrt{y(4 - x)(4 - z)} = 2y + \sqrt{xyz},\qquad \sqrt{z(4 - y)(4 - x)} = 2z + \sqrt{xyz}.$$
Cộng ba đẳng thức trên theo từng vế, ta có:
$$\sqrt{x(4 - y)(4 - z)} + \sqrt{y(4 - z)(4 - x)} + \sqrt{z(4 - x)(4 - y)} - \sqrt{xyz} = 2(x + y + z + \sqrt{xyz}) = 8.$$

*Nhận xét:* Tất cả các bạn tham gia giải bài toán này đều có kết quả đúng và lời giải ngắn gọn, nhưng cũng có vài bạn tính toán hơi dài dòng. — **VŨ ĐÌNH HÒA**

## Bài T3/283

*Các số thực không âm $a, b, c$ thỏa mãn điều kiện $a + 2b + 3c = 1$. Chứng minh rằng ít nhất một trong hai phương trình sau có nghiệm thực:*
$$4x^2 - 4(2a + 1)x + 4a^2 + 192abc + 1 = 0$$
$$4x^2 - 4(2b + 1)x + 4b^2 + 96abc + 1 = 0$$

**Lời giải.** Lần lượt xét các biệt thức $\Delta'$ của hai phương trình ta có:
$$\Delta'_1 = 16a(1 - 48bc) \quad \text{và} \quad \Delta'_2 = 16b(1 - 24ac).$$
Mặt khác:
$$(1 - 48bc) + (1 - 24ac) = 2[1 - 12c(a + 2b)] = 2[1 - 12c(1 - 3c)] = 2(6c - 1)^2 \ge 0.$$
Chứng tỏ trong $2$ biểu thức $1 - 48bc$ và $1 - 24ac$ ít nhất có $1$ biểu thức không âm, mà $a, b \ge 0$ nên trong $2$ biệt thức $\Delta'_1, \Delta'_2$ ít nhất có $1$ biệt thức không âm nên luôn có ít nhất $1$ phương trình có nghiệm.

*Nhận xét:* 1) Nhiều bạn sử dụng phương pháp phản chứng để giải bài toán này nhưng làm quá phức tạp; lời giải trình bày trên là đơn giản nhất. 2) Nhiều bạn trên cả nước có lời giải "giản dị" nhất. 3) Một số bạn sai lầm khi lí luận: $M \cdot N \ge 0$ mà $M \ge 0$ nên $N \ge 0$ (!). Lưu ý: khi $M = 0$ thì $N$ tùy ý. — **L.T.N**

## Bài T4/283

*Cho tứ giác (lồi) $ABCD$ và $M$ là trung điểm của $AB$. Xét điểm $P$ thuộc đoạn thẳng $AC$ sao cho hai đường thẳng $MP$ và $BC$ cắt nhau, gọi giao điểm đó là $T$. Gọi $Q$ là điểm thuộc đoạn thẳng $BD$ sao cho $\dfrac{BQ}{QD} = \dfrac{AP}{PC}$. Chứng minh rằng đường thẳng $TQ$ luôn đi qua một điểm cố định khi $P$ chạy trên đoạn $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p15-t4-283-tu-giac.svg' | relative_url }}" alt="Hình vẽ bài T4/283">
</figure>

**Lời giải.** Từ $C$ kẻ $CI$ ($I \in TQ$) và $CK$ ($K \in MT$) lần lượt song song với $BD$ và $AB$. Theo định lí Talet ta có:
$$\frac{BQ}{CI} = \frac{TB}{TC} = \frac{BM}{CK} = \frac{AM}{CK} = \frac{PA}{CP} = \frac{QB}{DQ}.$$
Suy ra $CI = DQ$. Mà $CI \parallel DQ$.

Do đó $CIDQ$ là hình bình hành. Vậy $N$ là trung điểm của $CD$, tức $TQ$ luôn đi qua điểm $N$ cố định khi $P$ chạy trên đoạn $AC$.

*Nhận xét:* 1) Một số bạn dùng định lí Mênêlauyt chứng minh. 2) Nhiều bạn trên cả nước có lời giải đúng và gọn. — **VŨ KIM THỦY**

## Bài T5/283

*Cho tam giác $ABC$ có diện tích bằng $1$ (đơn vị). Gọi $R$ và $r$ tương ứng là bán kính đường tròn ngoại tiếp và nội tiếp tam giác $ABC$. Chứng minh rằng*
$$\frac{2}{R} + \frac{3}{r} \ge 4\sqrt[4]{27}.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** Gọi $a, b, c$ là các cạnh, $p$ là nửa chu vi, $S$ là diện tích của $\triangle ABC$. Dễ dàng chứng minh được hai công thức diện tích sau:
$$S = \frac{1}{2}ar + \frac{1}{2}br + \frac{1}{2}cr = \frac{1}{2}(a + b + c)r = pr, \qquad (1)$$
$$S = \frac{1}{2}a \cdot h_a = \frac{1}{2}a \cdot \frac{bc}{2R} \quad (\text{do } \triangle ABH \sim \triangle ADC \text{ với } AH = h_a, AD = 2R). \qquad (2)$$
Từ $(1), (2)$ có: $\dfrac{2}{R} + \dfrac{3}{r} = \dfrac{8S}{abc} + \dfrac{3(a + b + c)}{2S}$.

Áp dụng bất đẳng thức Côsi cho $4$ số dương ta có:
$$\frac{2}{R} + \frac{3}{r} = \frac{8S}{abc} + \frac{3a}{2S} + \frac{3b}{2S} + \frac{3c}{2S} \ge 4\sqrt[4]{8S \cdot \frac{3a \cdot 3b \cdot 3c}{abc \cdot 2S \cdot 2S \cdot 2S}} = 4\sqrt[4]{\frac{27}{S^2}}.$$
Vậy $\dfrac{2}{R} + \dfrac{3}{r} \ge 4\sqrt[4]{\dfrac{27}{S^2}}$.

Đẳng thức xảy ra khi $\dfrac{8S}{abc} = \dfrac{3a}{2S} = \dfrac{3b}{2S} = \dfrac{3c}{2S} \iff a = b = c \iff \triangle ABC$ đều.

Nói riêng khi $S = 1$ thì $\dfrac{2}{R} + \dfrac{3}{r} \ge 4\sqrt[4]{27}$. Đẳng thức xảy ra khi $\triangle ABC$ đều với $a = b = c = \dfrac{2\sqrt[4]{27}}{3}$.

*Nhận xét:* 1) Có thể dùng $abc \le \dfrac{(a+b+c)^3}{27} = \dfrac{8p^3}{27}$ rồi áp dụng BĐT Côsi cho $4$ số. Bạn Nguyễn Thanh Hải (9Z, THCS Lý Thường Kiệt, Hà Nội) đã giải trường hợp tổng quát: $\dfrac{m}{R} + \dfrac{n}{r} \ge 4\sqrt[4]{\dfrac{mn^3}{2S^2}}$. 2) Với $S = 1$ cần nêu giá trị cụ thể $a = b = c = \dfrac{2\sqrt[4]{27}}{3}$. 3) Rất nhiều bạn trên cả nước có lời giải tốt. — **VIỆT HẢI**

## Bài T6/283

*So sánh hai số $a = (20^{2000} + 11^{2000})^{2001}$ và $b = (20^{2001} + 11^{2001})^{2000}$.*

**Lời giải.** *(của nhiều bạn)*
$$\begin{aligned}
a &= (20^{2000} + 11^{2000})^{2000}(20^{2000} + 11^{2000}) \\
&> (20^{2000} + 11^{2000})^{2000} \cdot 20^{2000} \\
&= (20^{2001} + 11^{2000} \cdot 20)^{2000} \\
&> (20^{2001} + 11^{2000} \cdot 11)^{2000} = b.
\end{aligned}$$

*Nhận xét:* Rất nhiều bạn trên cả nước có lời giải tốt. — **NGUYỄN VĂN MẬU**

## Bài T7/283

*Cho $k$ ($k \ge 2$) số thực dương $a_1, a_2, \dots, a_k$. Chứng minh rằng*
$$\frac{a_1^m}{a_2^n} + \frac{a_2^m}{a_3^n} + \dots + \frac{a_{k-1}^m}{a_k^n} + \frac{a_k^m}{a_1^n} \ge a_1^{m-n} + a_2^{m-n} + \dots + a_k^{m-n} \qquad (*)$$
*trong đó $m, n$ là các số nguyên dương.*

**Lời giải.** Có ba trường hợp:

*Trường hợp 1.* $m = n$. Theo bất đẳng thức Côsi ta có:
$$\frac{a_1^m}{a_2^m} + \frac{a_2^m}{a_3^m} + \dots + \frac{a_k^m}{a_1^m} \ge k.$$

*Trường hợp 2.* $m > n$. Ta có:
$$(m - n)\frac{a_1^m}{a_2^n} + n a_2^{m - n} \ge m\sqrt[m]{\left(\frac{a_1^m}{a_2^n}\right)^{m - n} \cdot (a_2^{m - n})^n} = m a_1^{m - n}.$$
Tương tự: $(m - n)\dfrac{a_2^m}{a_3^n} + n a_3^{m - n} \ge m a_2^{m - n}$, ..., $(m - n)\dfrac{a_k^m}{a_1^n} + n a_1^{m - n} \ge m a_k^{m - n}$.
Cộng theo từng vế rồi rút gọn ta có BĐT $(*)$.

*Trường hợp 3.* $m < n$. Ta có:
$$(n - m)\frac{a_1^m}{a_2^n} + m a_1^{m - n} \ge n\sqrt[n]{\left(\frac{a_1^m}{a_2^n}\right)^{n - m} \cdot (a_1^{m - n})^m} = n a_2^{m - n}.$$
Tương tự: $(n - m)\dfrac{a_2^m}{a_3^n} + m a_2^{m - n} \ge n a_3^{m - n}$, ..., $(n - m)\dfrac{a_k^m}{a_1^n} + m a_k^{m - n} \ge n a_1^{m - n}$.
Cộng theo từng vế rồi rút gọn ta có BĐT $(*)$.

*Nhận xét:* Đây là bài bất đẳng thức cổ điển, cơ bản. Tòa soạn nhận được lời giải của 255 bạn, hầu hết các bạn giải đúng. — **NGUYỄN MINH ĐỨC**

## Bài T8/283

*Xét dãy số thực $a_1, a_2, a_3, \dots$ thỏa mãn các điều kiện: $0 < a_n < 1$ và $a_{n+1}(1 - a_n) \ge \dfrac{1}{4}$ với mọi $n = 1, 2, 3, \dots$ Chứng minh rằng $\dfrac{1}{2} - \dfrac{1}{2n} < a_n \le \dfrac{1}{2}$ với mọi $n = 1, 2, 3, \dots$*

**Lời giải.** *(của bạn Đặng Thành Long, 10A Toán, ĐHQG Hà Nội)*

+ Ta chứng minh BĐT $a_n > \dfrac{1}{2} - \dfrac{1}{2n}$ bằng quy nạp.
Với $n = 1$ đúng. Giả sử đúng với $n = k$. Vì $a_k > \dfrac{1}{2} - \dfrac{1}{2k} \Rightarrow 1 - a_k < \dfrac{1}{2} + \dfrac{1}{2k} = \dfrac{k + 1}{2k}$.
Lại có $a_{k+1}(1 - a_k) \ge \dfrac{1}{4} \Rightarrow a_{k+1} > \dfrac{2k}{4(k + 1)} = \dfrac{k}{2(k + 1)} = \dfrac{1}{2} - \dfrac{1}{2(k + 1)}$.
BĐT đúng với $n = k + 1$. Vậy BĐT đúng với mọi $n \in \mathbb{N}^*$.

+ Tiếp theo ta chứng minh $a_n \le \dfrac{1}{2}$. Thật vậy, có
$$a_n(1 - a_n) \le \frac{1}{4} \le a_{n+1}(1 - a_n) \Rightarrow a_n \le a_{n+1}.$$
Vậy dãy $(a_n)$ tăng và bị chặn ($a_n < 1$). Do đó tồn tại $\lim\limits_{n \to \infty} a_n = a$. Qua giới hạn ở BĐT $a_{n+1}(1 - a_n) \ge \dfrac{1}{4}$ ta được $a(1 - a) \ge \dfrac{1}{4} \Rightarrow a = \dfrac{1}{2}$.
Do dãy $a_n$ đơn điệu tăng và $\lim\limits_{n \to \infty} a_n = \dfrac{1}{2}$ nên $a_n \le \dfrac{1}{2}$.

*Nhận xét:* 1) Rất nhiều bạn nhận xét rằng vì dãy $a_n = \dfrac{1}{2}$ thỏa mãn điều kiện bài toán nên kết luận như đầu bài $a_n < \dfrac{1}{2}$ là không đúng (lỗi khi biên tập in; đề in lần này đã sửa là $a_n \le \dfrac{1}{2}$). 2) Nhiều bạn trên cả nước có lời giải tốt. — **ĐẶNG HÙNG THẮNG**

## Bài T9/283

*Gọi $A, B, C$ là ba góc của tam giác $ABC$. Chứng minh rằng*
$$\left(1 + \cos^2\frac{A}{2}\right)\left(1 + \cos^2\frac{B}{2}\right)\left(1 + \cos^2\frac{C}{2}\right) < \left(1 + \frac{\sqrt{3}}{4}\right)^{3\sqrt{3}}.$$

**Lời giải.** *(của bạn Đặng Thành Long, 10T – ĐHKHTN, ĐHQG Hà Nội)*

Theo bất đẳng thức Côsi ta có:
$$\left(1 + \cos^2\frac{A}{2}\right)\left(1 + \cos^2\frac{B}{2}\right)\left(1 + \cos^2\frac{C}{2}\right) \le \frac{1}{27}\left(3 + \cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2}\right)^3. \qquad (1)$$
Trong tam giác ta có bất đẳng thức quen thuộc:
$$\cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2} \le \frac{9}{4}. \qquad (2)$$
Theo bất đẳng thức Bernoulli mở rộng ta có:
$$1 + \frac{3}{4} = 1 + \sqrt{3} \cdot \frac{\sqrt{3}}{4} < \left(1 + \frac{\sqrt{3}}{4}\right)^{\sqrt{3}} \Rightarrow \left(1 + \frac{3}{4}\right)^3 < \left(1 + \frac{\sqrt{3}}{4}\right)^{3\sqrt{3}}. \qquad (3)$$
Từ $(1), (2), (3)$ ta có:
$$\left(1 + \cos^2\frac{A}{2}\right)\left(1 + \cos^2\frac{B}{2}\right)\left(1 + \cos^2\frac{C}{2}\right) \le \left(\frac{3 + \frac{9}{4}}{3}\right)^3 = \left(1 + \frac{3}{4}\right)^3 < \left(1 + \frac{\sqrt{3}}{4}\right)^{3\sqrt{3}}.$$

*Nhận xét:* Đây là bài toán có nhiều bạn tham gia giải và có lời giải tốt. — **NGUYỄN MINH HÀ**

## Bài T10/283

*Chứng minh rằng nếu hai hình nón cùng nội tiếp một hình cầu và có diện tích xung quanh bằng nhau thì thể tích của chúng cũng bằng nhau. Điều ngược lại có đúng không?*

**Lời giải.** *(Nguyễn Xuân Trường, 11A1, THPT chuyên Vĩnh Phúc; Lê Quốc Thành, 11/1, THCB Nguyễn Duy Hiệu, Điện Bàn, Quảng Nam; Trần Thế Phiên, 11A1, THPT Bình Sơn, Quảng Ngãi; Nguyễn Thị Thanh Thảo, 10T, THPT chuyên Lê Quý Đôn, Bình Định và một số bạn khác)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p19-t10-283-hinh-non.svg' | relative_url }}" alt="Thiết diện qua trục của hình nón nội tiếp hình cầu">
</figure>

Gọi $O, R$ lần lượt là tâm và bán kính của hình cầu; $h, r$ và $l$ lần lượt là chiều cao, bán kính đáy và độ dài đường sinh của một hình nón (tròn xoay) nội tiếp hình cầu nói trên. Ta xét một thiết diện qua trục của hình nón nội tiếp hình cầu. Thiết diện này là một tam giác cân $CAB$ đỉnh $C$, nội tiếp một đường tròn $(O, R)$, có đáy $AB = 2r$, chiều cao $CH = h$ và cạnh bên $CA = CB = l$ (xem hình vẽ). Gọi $C'$ là điểm xuyên tâm đối của $C$ trên mặt cầu, thế thì trong tam giác $ACC'$ vuông ở $A$, đường cao $AH = r$ ta có hệ thức:
$$CA^2 = CC' \cdot CH, \quad \text{tức là } l^2 = 2Rh. \qquad (1)$$
Kí hiệu $S$ và $V$ lần lượt là diện tích xung quanh và thể tích của hình nón nội tiếp hình cầu $(O, R)$, ta có các công thức sau:
$$S = \pi r l, \qquad (2)$$
$$V = \frac{1}{3}\pi r^2 h. \qquad (3)$$
Từ các hệ thức $(1), (2)$ và $(3)$ ta thu được hệ thức sau:
$$S^2 = (6\pi R) V. \qquad (4)$$
Hệ thức $(4)$ chứng tỏ rằng: Nếu hai hình nón cùng nội tiếp một hình cầu có diện tích xung quanh $S_1, S_2$ và thể tích $V_1, V_2$ thì:
$$S_1 = S_2 \iff V_1 = V_2.$$
Hai hình nón có diện tích xung quanh bằng nhau khi và chỉ khi thể tích của chúng bằng nhau (tức là chúng tương đương với nhau).

*Nhận xét:* Bài toán trên không đòi hỏi tính toán phức tạp nhưng cần sáng tạo để không phải xét hai trường hợp $O$ nằm trong hay ngoài đường cao $CH$. Đáng tiếc một số bạn không đọc kĩ đề đã vội kết luận điều ngược lại không đúng. — **NGUYỄN ĐĂNG PHÁT**

## Bài L1/283

*Một cái xích được giữ trên mặt bàn nằm ngang không ma sát mà $\dfrac{1}{4}$ độ dài của xích được thả thõng bên cạnh bàn. Xích có chiều dài là $L$, có khối lượng là $m$ được phân bố đều cho mọi mắt xích. Tính công cần thiết để kéo phần xích bị thõng xuống trở lại mặt bàn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p19-l1-283-cai-xich.svg' | relative_url }}" alt="Cái xích thả thõng bên cạnh bàn">
</figure>

**Hướng dẫn giải.** Để kéo xích lên phải tác dụng vào $A$ một lực $F$ tối thiểu cũng bằng trọng lượng $P_{BC} = m_{BC} \cdot g$ của đoạn $BC$ bị thõng xuống. Khối lượng tính cho một đơn vị dài của xích là $\mu = \dfrac{m}{L}$.

Đặt $BC = x$ thì $m_{BC} = \mu x = \dfrac{m}{L}x$, và $F = P_{BC} = \dfrac{mg}{L}x$.

Công $dA$ cần thiết để kéo một đoạn xích là: $dA = F\,dx = \dfrac{mg}{L}x\,dx$.

Công $A$ cần thiết để kéo đoạn xích $\dfrac{L}{4}$ lên mặt bàn là:
$$A = \int_0^{L/4} \frac{mg}{L}x\,dx = \frac{1}{32}mgL.$$

Cũng có thể giải bài toán bằng cách áp dụng định luật bảo toàn cơ năng.

*Nhận xét:* Nhiều em trên cả nước có lời giải đúng và gọn. — **MAI ANH**

## Bài L2/283

*Cho mạch điện chứa $3$ linh kiện ghép nối tiếp: $R$, cuộn cảm $L$ và $C$, mỗi linh kiện chứa trong một hộp kín $X, Y, Z$ (hình vẽ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p20-l2-283-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện gồm các hộp kín X, Y, Z">
</figure>

*Đặt vào $2$ đầu $A, B$ của mạch điện $1$ hiệu điện thế xoay chiều $u = 8\sqrt{2}\sin 2\pi f t$. Khi $f = 50\text{ Hz}$, dùng một vôn kế đo lần lượt được $U_{AB} = U_{BC} = 5\text{ V}$; $U_{CD} = 4\text{ V}$; $U_{BD} = 3\text{ V}$. Dùng oát kế đo công suất mạch được $P = 1{,}6\text{ W}$. Khi $f > 50\text{ Hz}$ thì số chỉ ampe kế giảm. Biết $R_A \approx 0$; $R_V \approx \infty$.*
*a) Mỗi hộp kín $X, Y, Z$ chứa linh kiện gì?*
*b) Tìm giá trị của các linh kiện.*

**Hướng dẫn giải.**

a) Dựa vào dữ kiện cho trong đề bài để lập luận cụ thể xem mỗi hộp $X, Y, Z$ có thể chứa linh kiện gì. Cũng có thể lập luận đơn giản như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/287/figures/p20-l2-283-gian-do-vecto.svg' | relative_url }}" alt="Giản đồ véctơ điện áp của mạch RLC">
</figure>

Theo đề bài ta có: $U_{AD} = U_{AB} + U_{BD}$ ($= 5 + 3 = 8$) và $U_{BC}^2 = U_{CD}^2 + U_{BD}^2$ ($5^2 = 4^2 + 3^2$), suy ra giản đồ véctơ có dạng như hình vẽ. Biết trong mạch $RLC$ không phân nhánh luôn có $\vec{U}_C \perp \vec{U}_R \Rightarrow \vec{U}_{AB}$ biểu diễn hiệu điện thế $2$ đầu điện trở $R$ ($X$ chứa $R$), và $\vec{U}_{CD}$ biểu diễn hiệu điện thế hai đầu tụ điện ($Z$ chứa $C$). Ngoài ra $\vec{U}_{BC}$ sớm pha so với $\vec{U}_{AB}$, chứng tỏ cuộn cảm $L$ có điện trở thuần $r$, $\vec{U}_{BD}$ biểu diễn $\vec{U}_r$, và $Y$ chứa cuộn cảm có độ tự cảm $L$ và điện trở thuần $r$.

b) Theo đề bài thì mạch có cộng hưởng, do đó
$$I = \frac{P}{U_R + U_r} = 0{,}2\text{ A} \Rightarrow R = \frac{U_{AB}}{I} = 25\,\Omega.$$
Khi đó $Z_L = Z_C = \dfrac{U_{CD}}{I} = 20\,\Omega \Rightarrow L = \dfrac{1}{5\pi}\text{ H}$; $C = \dfrac{1}{2\pi}\cdot 10^{-3}\text{ F}$; và $r = \dfrac{U_r}{I} = \dfrac{U_{BD}}{I} = 15\,\Omega$.

*Nhận xét:* Nhiều em trên cả nước có lời giải gọn và đúng. — **MAI ANH**
