---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 441)"
slug: "09-giai-bai-ky-truoc-441"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Nguyễn Anh Quân, Nguyễn Thanh Hồng, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Nguyễn Anh Dũng, Nguyễn Văn Mậu, Nguyễn Xuân Quang, Đặng Thanh Hải"
issue: 445
month: "07"
year: 2014
magazine_pages: "18–23"
pages: "18–23"
lang: vi
permalink: /thtt/445/09-giai-bai-ky-truoc-441/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/441 (Lớp 6)

*Có bao nhiêu bộ ba số nguyên dương $(a; b; c)$ thỏa mãn $\text{BCNN}(a, b) = 1000$, $\text{BCNN}(b, c) = 2000$, $\text{BCNN}(a, c) = 2000$?*

**Lời giải.** Từ giả thiết suy ra mỗi số $a, b, c$ đều là ước số của $2000 = 2^4 \cdot 5^3$, do đó chúng có dạng $a = 2^m \cdot 5^r, b = 2^n \cdot 5^s, c = 2^t \cdot 5^v$. Do $\text{BCNN}(a, b) = 2^3 \cdot 5^3$ thì số lớn nhất trong hai số mũ $m, n$ bằng $3$ và số lớn nhất trong hai số mũ $r, s$ bằng $3$. Do $\text{BCNN}(a, c) = 2^4 \cdot 5^3$ thì số lớn nhất trong hai số mũ $m, t$ bằng $4$ và số lớn nhất trong hai số mũ $r, v$ bằng $3$. Do $\text{BCNN}(b, c) = 2^4 \cdot 5^3$ thì số lớn nhất trong hai số mũ $n, t$ bằng $4$ và số lớn nhất trong hai số mũ $s, v$ bằng $3$. Từ các điều trên phải xảy ra $t = 4$. Ta có bảng các giá trị các số mũ của bộ số $(a; b; c)$ thỏa mãn giả thiết:

- Bộ $(m; n; t)$ có 7 bộ: $(3;3;4), (3;2;4), (3;1;4), (3;0;4), (2;3;4), (1;3;4), (0;3;4)$.
- Bộ $(r; s; v)$ có 10 bộ: $(3;3;3), (3;3;2), (3;3;1), (3;3;0), (3;2;3), (3;1;3), (3;0;3), (2;3;3), (1;3;3), (0;3;3)$.

Kết hợp 7 bộ số mũ $(m; n; t)$ và 10 bộ số mũ $(r; s; v)$ thỏa mãn giả thiết sẽ có $7 \times 10 = 70$ bộ số $(a; b; c)$ thỏa mãn đề bài. $\square$

**Nhận xét.** Các bạn gửi bài giải đều không nêu đủ số nghiệm. — *VIỆT HẢI*

---

## Bài T2/441 (Lớp 7)

*Cho tam giác $ABC$ cân tại $A$ có $\widehat{BAC} = 100^\circ$, điểm $D$ thuộc đoạn $BC$ sao cho $\widehat{CAD} = 20^\circ$, trên tia $AD$ lấy điểm $E$ sao cho tam giác $ACE$ cân tại $C$. Tính số đo các góc trong của tam giác $BDE$.*

**Lời giải.** Kẻ tia phân giác $BF$ của $\widehat{ABD}$ ($F \in AD$), ta có $\widehat{ABF} = \widehat{DBF} = 20^\circ$ (do $\triangle ABC$ có $\widehat{ABC} = \widehat{ACB} = 40^\circ$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/t2-441-tam-giac.svg' | relative_url }}" alt="Hình vẽ giải bài T2/441">
  <figcaption>Hình vẽ giải Bài T2/441</figcaption>
</figure>

Theo giả thiết, $\widehat{CAD} = 20^\circ \implies \widehat{BAF} = 100^\circ - 20^\circ = 80^\circ \implies \widehat{BFA} = 180^\circ - 80^\circ - 20^\circ = 80^\circ = \widehat{BAF} \implies \triangle BAF$ cân tại $B \implies BF = BA$.

Ta lại có $AB = AC = CE \implies BF = CE$. Xét $\triangle FBD$ và $\triangle CED$ có $\widehat{B_1} = \widehat{E_1} = 20^\circ$, $BF = EC$, $\widehat{BFD} = \widehat{ECD}$ (do $\widehat{B_1} = \widehat{E_1}$ và $\widehat{D_1} = \widehat{D_2}$), do đó $\triangle FBD = \triangle CED$ (g.c.g), suy ra $BD = DE$. $\triangle DBE$ cân tại $D$, có $\widehat{BDE} = \widehat{BAD} + \widehat{ABD} = 80^\circ + 40^\circ = 120^\circ$, suy ra $\widehat{DBE} = \widehat{DEB} = \dfrac{180^\circ - 120^\circ}{2} = 30^\circ$.

Vậy các góc trong của $\triangle BDE$ là $\widehat{BDE} = 120^\circ$; $\widehat{DBE} = \widehat{DEB} = 30^\circ$. $\square$

**Nhận xét.** Ngoài cách giải trên, các bạn còn đưa ra nhiều cách giải khác (vẽ thêm tam giác đều $BDK$ hoặc lấy điểm $H$ trên tia $DC$ sao cho $DH = DE$). Nhiều bạn có lời giải ngắn gọn hoặc có nhiều cách giải ở Phú Thọ, Vĩnh Phúc, Nam Định, Hưng Yên, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Phú Yên. — *NGUYỄN XUÂN BÌNH*

---

## Bài T3/441

*Tổng của $m$ số nguyên dương chẵn khác nhau và của $n$ số nguyên dương lẻ khác nhau bằng $2014$. Tìm giá trị lớn nhất của $3m + 4n$.*

**Lời giải.** Tổng của $m$ số nguyên dương chẵn đôi một khác nhau luôn lớn hơn hay bằng:

$$2 + 4 + \dots + 2m = \frac{(2 + 2m)m}{2} = m^2 + m. \tag{1}$$

Tổng của $n$ số nguyên dương lẻ đôi một khác nhau luôn lớn hơn hay bằng:

$$1 + 3 + \dots + (2n - 1) = \frac{(1 + 2n - 1)n}{2} = n^2. \tag{2}$$

Từ (1) và (2) suy ra $m^2 + m + n^2 \le 2014 \implies \left(m + \dfrac{1}{2}\right)^2 + n^2 \le 2014\dfrac{1}{4}$. Áp dụng BĐT Bunyakovsky ta có:

$$3m + 4n = 3\left(m + \frac{1}{2}\right) + 4n - \frac{3}{2} \le \sqrt{(3^2 + 4^2)\left(\left(m + \frac{1}{2}\right)^2 + n^2\right)} - \frac{3}{2} = 5\sqrt{2014\frac{1}{4}} - \frac{3}{2} \approx 222{,}902.$$

Do $m, n$ nguyên dương, giả sử $3m + 4n = 222$ thì $n$ chia hết cho $3$, với $t$ nguyên dương ta có hệ:

$$\begin{cases} m = 74 - 4t \\ n = 3t \\ m^2 + m + n^2 \le 2014. \end{cases} \tag{3}$$

Thay $m, n$ vào (3) và biến đổi ta được $25t^2 - 596t + 3536 \le 0$ (4). Giải BPT (4) và chú ý $t$ nguyên dương ta được $t = 12$, khi đó $m = 26; n = 36$.

Ta có tổng của $26$ số nguyên dương chẵn đầu tiên và $36$ số nguyên dương lẻ đầu tiên là $2 + 4 + \dots + 50 + 52 + 1 + 3 + \dots + 71 = 1998$. Do $2014 - 1998 = 16$, ta có thể thay $52$ bởi $68$. Vậy giá trị lớn nhất của $3m + 4n$ bằng $222$ khi $m = 26; n = 36$, chẳng hạn $2 + 4 + \dots + 50 + 68 + 1 + 3 + \dots + 71 = 2014$. $\square$

**Nhận xét.** Chỉ có hai bạn đưa ra lời giải đúng và đầy đủ là *Đặng Quỳnh Anh* và *Lê Quang Dũng* (Thanh Hóa). — *NGUYỄN ANH QUÂN*

---

## Bài T4/441

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Qua các điểm $A, B, C$ ta vẽ ba đường thẳng song song với nhau (không song song với cạnh nào của tam giác $ABC$). Các đường thẳng này cắt $(O)$ theo thứ tự tại $A_1, B_1, C_1$ khác $A, B, C$. Chứng minh rằng trực tâm của các tam giác $A_1BC, C_1AB, B_1CA$ thẳng hàng.*

**Lời giải.** Gọi $H_1, H_2, H_3$ thứ tự là trực tâm các tam giác $A_1BC, B_1CA, C_1AB$; $H$ là trực tâm tam giác $ABC$, $K$ là hình chiếu của $C$ lên $A_1B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/t4-441-truc-tam.svg' | relative_url }}" alt="Hình vẽ giải bài T4/441">
  <figcaption>Hình vẽ giải Bài T4/441</figcaption>
</figure>

Xét hai tam giác vuông $A_1KH_1$ và $CKB$, có $\widehat{KA_1H_1} = \widehat{KCB}$, suy ra $\triangle A_1KH_1 \sim \triangle CKB$, ta có:

$$\frac{A_1H_1}{BC} = \frac{A_1K}{KC} = \cot\widehat{BA_1C} = \cot\widehat{BAC} \implies A_1H_1 = BC\cot A.$$

Tương tự, $AH = BC\cot A$, suy ra $AH = A_1H_1$ (1). Mặt khác, $A_1H_1 \perp BC, AH \perp BC$ nên $A_1H_1 \parallel AH$ (2). Từ (1), (2) suy ra $AHH_1A_1$ là hình bình hành, dẫn đến $AA_1 \parallel HH_1$. Tương tự, ta có $BB_1 \parallel HH_2$, $CC_1 \parallel HH_3$, mà $AA_1 \parallel BB_1 \parallel CC_1$. Do đó $H_1, H_2, H_3, H$ thẳng hàng. $\square$

**Nhận xét.** Cả bốn bạn tham gia giải đều cho lời giải đúng: *Nguyễn Đức Thuận* (Phú Thọ), *Lê Quang Dũng* (Thanh Hóa), *Lê Duy Anh* (Hà Nội), *Nguyễn Hữu Huy* (Vĩnh Phúc). — *NGUYỄN THANH HỒNG*

---

## Bài T5/441

*Giải hệ phương trình:*

$$\begin{cases} (1 + x)(1 + x^2)(1 + x^4) = 1 + y^7 & (1) \\ (1 + y)(1 + y^2)(1 + y^4) = 1 + x^7. & (2) \end{cases}$$

**Lời giải** *(Dựa theo lời giải của bạn Vũ Thị Thi, 8A, THCS Hành Phước, Nghĩa Hành, Quảng Ngãi)*.

HPT (1), (2) tương đương với:

$$\begin{cases} x + x^2 + x^3 + x^4 + x^5 + x^6 + x^7 = y^7 \\ y + y^2 + y^3 + y^4 + y^5 + y^6 + y^7 = x^7 \end{cases}$$
$$\implies x + x^2 + x^3 + x^4 + x^5 + x^6 + x^7 = -(y + y^2 + y^3 + y^4 + y^5 + y^6 + y^7)$$
$$\Leftrightarrow x(x + 1)(x^4 + x^2 + 1) = -y(y + 1)(y^4 + y^2 + 1). \tag{3}$$

- Nếu $x = 0$ thì từ (1) suy ra $y = 0$. Ta thấy $(0; 0)$ là một nghiệm.
- Nếu $x = -1$ thì từ (1) suy ra $y = -1$. Ta thấy $(-1; -1)$ cũng là một nghiệm.
- Nếu $x < -1$ thì $\text{VT}(3) > 0 \implies y(y + 1) < 0 \Leftrightarrow -1 < y < 0$. Khi đó $\text{VT}(1) < 0$, $\text{VP}(1) > 0$, mâu thuẫn.
- Nếu $x > 0$ thì $\text{VT}(3) > 0 \implies y(y + 1) < 0 \Leftrightarrow -1 < y < 0$. Khi đó $\text{VT}(1) > 1$, $\text{VP}(1) < 1$, mâu thuẫn.
- Nếu $-1 < x < 0$ thì $\text{VT}(3) < 0 \implies y(y + 1) > 0 \Leftrightarrow \left[\begin{array}{l} y > 0 \\ y < -1. \end{array}\right.$ Với $y > 0$ thì $\text{VT}(2) > 1, \text{VP}(2) < 1$ (mâu thuẫn); với $y < -1$ thì $\text{VT}(2) < 0, \text{VP}(2) > 0$ (mâu thuẫn).

Vậy hệ đã cho có hai nghiệm $(x; y)$ là $(0; 0)$ và $(-1; -1)$. $\square$

**Nhận xét.** Ngoài bạn Thi, các bạn *Lê Duy Anh* (Hà Nội), *Đinh Trung Thành* (Phú Thọ), *Lê Phước Định* (Quảng Nam), *Nguyễn Bảo Trâm* (Bình Định) cũng có lời giải tốt. — *TRẦN HỮU NAM*

---

## Bài T6/441

*Tìm tất cả các đa thức $P(x)$ với hệ số thực thỏa mãn các điều kiện sau:*

$$\begin{cases} P(x) - 10 = \sqrt{P(x^2 + 3) - 13} \quad (x \ge 0) & (1) \\ P(2014) = 2024. & (2) \end{cases}$$

**Lời giải.** Từ điều kiện (1) ta có $P(x^2 + 3) = (P(x) - 10)^2 + 13$ (3). Thay $x = 2014$ vào (3) và áp dụng (2) ta được:

$$P(2014^2 + 3) = (P(2014) - 10)^2 + 13 = (2024 - 10)^2 + 13 = (2014^2 + 3) + 10.$$

Đặt $x_1 = 2014^2 + 3$ thì ta có $P(x_1) = x_1 + 10$. Lại đặt $x_2 = x_1^2 + 3$, từ (3) suy ra $P(x_2) = x_2 + 10$. Bằng quy nạp ta chứng minh được $P(x_n) = x_n + 10$, trong đó $x_0 = 2014$, $x_n = x_{n-1}^2 + 3$ ($n \in \mathbb{N}^*$). Nhận thấy $x_0 < x_1 < x_2 < \dots$.

Xét đa thức $Q(x) = P(x) - (x + 10)$, ta có $Q(x_n) = 0$ với mọi $n = 0, 1, 2, 3, \dots$. Điều này chứng tỏ $Q(x) \equiv 0$, suy ra $P(x) = x + 10$ với mọi $x$. Thử lại thấy thỏa mãn (1) và (2). Vậy $P(x) = x + 10$. $\square$

**Nhận xét.** 1. Kết quả tổng quát: nếu $P(x) - a = \sqrt{P(x^2 + b) - a - b}$ ($x \ge 0$) và $P(x_0) = x_0 + a$ ($x_0 > 0$) thì $P(x) = x + a$. 2. Tuyên dương nhiều bạn có lời giải tốt ở Hà Nội, Hưng Yên, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hòa Bình, Hà Tĩnh, Nghệ An, Thanh Hóa, Vĩnh Long, Vũng Tàu. — *PHẠM THỊ BẠCH NGỌC*

---

## Bài T7/441

*Cho tam giác $ABC$. Kí hiệu $h_a, h_b, h_c$ theo thứ tự là độ dài của các đường cao; $l_a, l_b, l_c$ theo thứ tự là độ dài của các đường phân giác trong kẻ từ các đỉnh $A, B, C$ của tam giác $ABC$. Chứng minh rằng:*

$$\frac{1}{h_a h_b} + \frac{1}{h_b h_c} + \frac{1}{h_c h_a} \ge \frac{1}{l_a^2} + \frac{1}{l_b^2} + \frac{1}{l_c^2}.$$

**Lời giải.** Với $\triangle ABC$, ta có $2S = ah_a = bh_b = ch_c \implies \dfrac{1}{h_a h_b} + \dfrac{1}{h_b h_c} + \dfrac{1}{h_c h_a} = \dfrac{ab + bc + ca}{4S^2}$ (1).

$$l_a = \frac{2bc\cos\frac{A}{2}}{b + c} = \frac{2bc\sin\frac{A}{2}\cos\frac{A}{2}}{(b + c)\sin\frac{A}{2}} = \frac{bc\sin A}{(b + c)\sin\frac{A}{2}} = \frac{2S}{(b + c)\sin\frac{A}{2}}$$
$$\implies \frac{1}{l_a^2} = \frac{(b + c)^2\sin^2\frac{A}{2}}{4S^2} = \frac{(b + c)^2(1 - \cos A)}{8S^2} = \frac{(b + c)^2 - (b + c)^2\cos A}{8S^2}. \tag{2}$$

Lại có $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$ và $(b + c)^2 \ge 4bc$ nên $(b + c)^2\cos A \ge 2(b^2 + c^2 - a^2)$ (3). Từ (2), (3) suy ra:

$$\frac{1}{l_a^2} \le \frac{(b + c)^2 - 2(b^2 + c^2 - a^2)}{8S^2} = \frac{2a^2 + 2bc - b^2 - c^2}{8S^2}.$$

Tương tự với $\dfrac{1}{l_b^2}$ và $\dfrac{1}{l_c^2}$. Cộng theo từng vế ba bất đẳng thức trên và lưu ý (1), ta có:

$$\frac{1}{l_a^2} + \frac{1}{l_b^2} + \frac{1}{l_c^2} \le \frac{ab + bc + ca}{4S^2} = \frac{1}{h_a h_b} + \frac{1}{h_b h_c} + \frac{1}{h_c h_a}.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

**Nhận xét.** 1. Từ $\dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} = \dfrac{1}{r}$ suy ra kết quả đẹp $\dfrac{1}{3r^2} \ge \dfrac{1}{l_a^2} + \dfrac{1}{l_b^2} + \dfrac{1}{l_c^2}$. 2. Các bạn có bài giải tốt ở Quảng Nam, Gia Lai, Hòa Bình, Bà Rịa – Vũng Tàu, Hà Tĩnh, Nghệ An. — *NGUYỄN ANH DŨNG*

---

## Bài T8/441

*Biết rằng $0 < x < \dfrac{\pi}{2}$. Hãy chứng minh trong hai số $\left(\dfrac{1}{\sin x}\right)^{\frac{1}{\cos^2 x}}, \left(\dfrac{1}{\cos x}\right)^{\frac{1}{\sin^2 x}}$ có ít nhất một số lớn hơn $\sqrt{3}$.*

**Lời giải** *(Theo đa số các bạn)*. Trong khoảng $\left(0; \dfrac{\pi}{2}\right)$ thì $0 < \sin 2x \le 1$ nên $\dfrac{1}{\sin x\cos x} \ge 2 > \sqrt{3}$. Vậy nếu cả hai số đều nhỏ hơn hoặc bằng $\sqrt{3}$ thì:

$$\begin{cases} \left(\dfrac{1}{\sin x}\right)^{\frac{1}{\cos^2 x}} \le \sqrt{3} \\ \left(\dfrac{1}{\cos x}\right)^{\frac{1}{\sin^2 x}} \le \sqrt{3} \end{cases} \Leftrightarrow \begin{cases} \dfrac{1}{\sin x} \le 3^{\frac{\cos^2 x}{2}} \\ \dfrac{1}{\cos x} \le 3^{\frac{\sin^2 x}{2}}. \end{cases}$$

Suy ra $2 \le \dfrac{1}{\sin x\cos x} \le 3^{\frac{\cos^2 x}{2} + \frac{\sin^2 x}{2}} = \sqrt{3}$, mâu thuẫn. Ta có đpcm. $\square$

**Nhận xét.** Nhiều bạn có lời giải đúng ở Hà Tĩnh, Thanh Hóa, Bình Định, Hưng Yên, Gia Lai, Hà Nội, Vĩnh Long, Nghệ An, TP. Hồ Chí Minh, Đắk Lắk, Quảng Bình. — *NGUYỄN VĂN MẬU*

---

## Bài L1/441

*Một đứa trẻ dùng một sợi dây có độ dài $l$ để điều khiển một mô hình máy bay có khối lượng $m$. Đứa trẻ cầm đầu dây di chuyển trong mặt phẳng nằm ngang theo đường tròn bán kính $r$. Máy bay chuyển động trong mặt phẳng nằm ngang với vận tốc không đổi $v$ theo đường tròn bán kính $R > r$, ở độ cao $h$ bên trên mặt phẳng chuyển động của nắm tay. Các tâm của hai vòng tròn cùng nằm trên một đường thẳng đứng. Trục của máy bay nằm ngang, hướng theo phương tiếp tuyến với quỹ đạo của nó. Mặt phẳng của các cánh cũng nằm ngang. Hãy xác định lực nâng tác dụng lên mô hình.*

**Lời giải.** Kí hiệu $\alpha$ là góc lập bởi sợi dây và phương thẳng đứng. Lực căng dây $T$ có thành phần thẳng đứng và nằm ngang lần lượt là $T_1$ và $T_2$. Ta có:

$$T_1 = T\cos\alpha = T\frac{h}{l}; \qquad T_2 = T\sin\alpha = T\sqrt{1 - \frac{h^2}{l^2}}.$$

Lực nâng máy bay: $F = mg + T_1 = mg + T\dfrac{h}{l}$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/445/figures/l1-441-may-bay.svg' | relative_url }}" alt="Hình vẽ giải bài L1/441">
  <figcaption>Hình chiếu lên mặt phẳng quỹ đạo của máy bay (Bài L1/441)</figcaption>
</figure>

Trên hình vẽ, $B$ là máy bay, $A$ là hình chiếu của nắm tay lên mặt phẳng quỹ đạo của máy bay. Ta có:

$$F_{ht} = T_2\cos\beta = T\sqrt{1 - \frac{h^2}{l^2}}\cos\beta = m\frac{v^2}{R}. \tag{2}$$

Dùng định lí hàm số côsin cho tam giác $OAB$ ta tính được:

$$\cos\beta = \frac{R^2 + l^2 - r^2 - h^2}{2R\sqrt{l^2 - h^2}}. \tag{3}$$

Từ (1), (2) và (3) ta tìm được:

$$F = m\left(g + \frac{2v^2 h}{R^2 + l^2 - r^2 - h^2}\right). \square$$

**Nhận xét.** Bạn *Nguyễn Mạnh Dân*, 10A3, THPT Chuyên **Vĩnh Phúc** có lời giải đúng. — *NGUYỄN XUÂN QUANG*

---

## Bài L2/441

*Cần lắp một cầu chì bảo hiểm vào mạch điện có một dây đồng đường kính $d = 2\text{ mm}$, với yêu cầu là khi dây đồng nóng thêm $\Delta T = 8^\circ\text{C}$ thì dây chì ở cầu chì sẽ nóng chảy. Tính đường kính $d'$ của dây chì cần chọn, cho biết: Đồng có khối lượng riêng $D = 8600\text{ kg/m}^3$, nhiệt dung riêng $c = 395\text{ J/kg}\cdot\text{độ}$, điện trở suất $\rho = 1{,}72 \cdot 10^{-8}\;\Omega\text{m}$; Chì có khối lượng riêng $D' = 11300\text{ kg/m}^3$, nhiệt dung riêng $c' = 131\text{ J/kg}\cdot\text{độ}$, nhiệt độ ban đầu $T_0 = 27^\circ\text{C}$, nhiệt nóng chảy $\lambda' = 25000\text{ J/kg}$, điện trở suất $\rho' = 21 \cdot 10^{-8}\;\Omega\text{m}$; Chì nóng chảy ở $327^\circ\text{C}$.*

**Lời giải.** Do dây đồng và dây chì mắc nối tiếp nên cường độ dòng điện $I$ chạy qua dây đồng và dây chì như nhau.

- Khi dòng điện chạy qua dây đồng, ta có PT cân bằng nhiệt: $mc\Delta T = I^2 R \Leftrightarrow DSlc\Delta T = I^2\rho\dfrac{l}{S} \implies DS^2 c\Delta T = I^2\rho$ (1).
- Tại thời điểm dây chì nóng chảy, ta có PT cân bằng nhiệt: $m'c'\Delta T' + m'\lambda' = I^2 R' \Leftrightarrow D'S'l'c'\Delta T' + D'S'l'\lambda' = I^2\rho'\dfrac{l'}{S'} \implies D'S'^2(c'\Delta T' + \lambda') = I^2\rho'$ (2).

Từ (1), (2) và $\Delta T = 8^\circ\text{C}$, $\Delta T' = 327 - 27 = 300^\circ\text{C}$, $S = \dfrac{\pi d^2}{4}$, $S' = \dfrac{\pi d'^2}{4}$, ta có:

$$\frac{\rho}{\rho'} = \frac{Dd^4 c\Delta T}{D'd'^4(c'\Delta T' + \lambda')} \implies d' = \sqrt[4]{\frac{\rho'}{\rho}\cdot\frac{Dc\Delta T}{D'(c'\Delta T' + \lambda')}}\cdot d.$$

Thay số ta tính được: $d' = 1{,}644\text{ (mm)}$. $\square$

*(Ghi chú: Trên bản in biểu thức dưới căn in ngược $\frac{\rho}{\rho'}$, nhưng kết quả số $d' = 1{,}644\text{ mm}$ ứng với $\frac{\rho'}{\rho}$ đúng theo tỉ số suy ra từ phương trình.)*

**Nhận xét.** Bạn *Nguyễn Văn Hùng* (Bình Phước) và bạn *Phan Quốc Vương* (Nghệ An) có lời giải đúng. — *ĐẶNG THANH HẢI*
