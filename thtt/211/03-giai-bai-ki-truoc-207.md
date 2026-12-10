---
layout: thtt_article
title: "Giải bài kì trước (T1/207 – T10/207, L1/207 – L2/207)"
slug: "03-giai-bai-ki-truoc-207"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 211
month: 1
year: 1995
magazine_pages: "3–8"
lang: vi
permalink: /thtt/211/03-giai-bai-ki-truoc-207/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Tiêu đề mục Giải bài kì trước">
</figure>

## Bài T1/207
*Tìm tất cả các số hữu tỉ $x$ để số $m = \sqrt{x^2 + 19x + 93}$ là số hữu tỉ.*

**Lời giải:** Giả sử $x$ và $m \in \mathbb{Q}$. Khi đó $m - x \in \mathbb{Q}$.

Vậy giả sử $\sqrt{x^2 + 19x + 93} - x = y \in \mathbb{Q}$.

Ta có $x^2 + 19x + 93 = x^2 + 2xy + y^2 \quad (1) \Rightarrow x(19 - 2y) = y^2 - 93$.

Dễ thấy $19 - 2y \neq 0$ (vì nếu $19 - 2y = 0$ suy ra $y = 19/2$. Thay giá trị này của $y$ vào $(1)$ ta có $93 = 19^2/4$. Vô lí). Vậy có:

$$x = \frac{y^2 - 93}{19 - 2y}, \qquad y \in \mathbb{Q}. \tag{2}$$

Ngược lại nếu $x$ thỏa mãn $(2)$ (với $y \neq 19/2$) ta có:

$$\begin{aligned}
\sqrt{x^2 + 19x + 93} &= \sqrt{\left(\frac{y^2 - 93}{19 - 2y}\right)^2 + 19\cdot\frac{y^2 - 93}{19 - 2y} + 93} \\
&= \frac{\sqrt{y^4 - 38y^3 + 547y^2 - 3534y + 93^2}}{|19 - 2y|} \\
&= \frac{y^2 - 19y + 93}{|19 - 2y|} \in \mathbb{Q}, \quad \text{với mọi } y \in \mathbb{Q}, \; y \neq \frac{19}{2}.
\end{aligned}$$

Vậy tất cả các số hữu tỉ $x$ cần tìm là các số có dạng $(2)$ và chỉ những số có dạng ấy mà thôi.

**Nhận xét:** Tất cả các lời giải gửi đến đều thiếu phần nghiệm lại dạng $(2)$ của $x$.

*TỐ NGUYÊN*

## Bài T2/207
*Tồn tại hay không số tự nhiên $n$ thỏa mãn: $n^2 + 2^n$ chia hết cho $1994$?*

**Nhận xét 1:** Bạn *Trịnh Kim Chi* (9TPTNK Hà Tĩnh) đã đề xuất bài toán tổng quát sau:

> **Bài toán tổng quát:** Cho số nguyên tố $p$ có dạng $p = 4k + 1$ ($k \in \mathbb{N}^*$). Hỏi có tồn tại hay không số tự nhiên $n$ thỏa mãn $n^2 + 2^n$ chia hết cho $2p$?

Bạn Chi có phương pháp và ý tưởng đúng trong việc giải quyết bài toán vừa nêu. Tuy nhiên, do mắc sai lầm trong tính toán nên bạn đã cho lời giải sai. Dựa theo phương pháp và ý tưởng của bạn Trịnh Kim Chi, dưới đây chúng tôi trình bày một lời giải cho Bài toán tổng quát nêu trên.

**Lời giải:** Ta có: $4k \equiv -1 \pmod{p}$, $4k - 1 \equiv -2 \pmod{p}$, ..., $2k + 1 \equiv -2k \pmod{p}$. Suy ra:

$$(4k)! \equiv [(2k)!]^2 \pmod{p}.$$

Mặt khác, theo Định lí Wilson ta có $(4k)! + 1 \equiv 0 \pmod{p}$. Do đó:

$$[(2k)!]^2 + 1 \equiv 0 \pmod{p}. \tag{1}$$

Xét $n = 4k\cdot(2k)!$. Theo định lí Fecma nhỏ, ta có:

$$2^n - 1 = \left[2^{(2k)!}\right]^{4k} - 1 \equiv 0 \pmod{p}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:

$$n^2 + 2^n = [4k\cdot(2k)!]^2 + 2^{4k\cdot(2k)!} \equiv [(2k)!]^2 + 1 \equiv 0 \pmod{p}.$$

Hơn nữa, dễ thấy $n^2 + 2^n \equiv 0 \pmod{2}$ và $(2, p) = 1$. Suy ra: $n^2 + 2^n \equiv 0 \pmod{2p}$.

Vậy tóm lại, câu trả lời của bài toán là có và số $n$ thỏa điều kiện của bài toán, chẳng hạn là $n = 4k\cdot(2k)!$.

Chọn $k = 249$ ($p = 997$, $2p = 1994$), từ kết quả của bài toán tổng quát ta có kết quả của bài đã ra.

**Nhận xét:**
1. Trong lời giải của mình bạn Chi đã chọn $n = (2k)!$. Có thể thấy cách chọn đó không thích hợp, chẳng hạn khi $k = 1$.
2. Trong số các bạn gửi lời giải tới Tòa soạn chỉ có ba bạn: *Trịnh Kim Chi*, *Phạm Huy Tùng* (9A, Bế Văn Đàn, Hà Nội) và *Trịnh Anh Vũ* (9T, Lê Quý Đôn, Long Khánh, Đồng Nai) đưa ra câu trả lời đúng cho câu hỏi của bài ra. Bạn Tùng có lời giải không hoàn chỉnh; bạn Vũ cho lời giải sai vì cho rằng từ $a\cdot b \equiv 0 \pmod{c}$ và $a \not\equiv 0 \pmod{c}$ suy ra $b \equiv 0 \pmod{c}$.
3. Nhiều bạn đưa ra câu trả lời sai cho câu hỏi của bài ra, do đã mắc phải một trong các sai lầm về kiến thức cơ bản sau:
   - *Sai lầm 1:* Nếu $a \equiv 0 \pmod{c}$ và $b \not\equiv 0 \pmod{c}$ thì $a \not\equiv 0 \pmod{b}$.
   - *Sai lầm 2:* Nếu $m$ là ước số chung của $a$ và $b$ thì từ $a \equiv b \pmod{c} \Rightarrow \dfrac{a}{m} \equiv \dfrac{b}{m} \pmod{c}$.
4. Từ lời giải đã trình bày ở trên các bạn có thể chỉ ra vô số số tự nhiên $n$ thỏa điều kiện đặt ra trong Bài toán tổng quát.
5. Cuối cùng, xin nhắc lại *Định lí Wilson* để các bạn tiện theo dõi lời giải: «Nếu $p$ là số nguyên tố thì $(p - 1)! + 1 \equiv 0 \pmod{p}$».

*NGUYỄN KHẮC MINH*

## Bài T3/207
*Chứng minh rằng đa thức*

$$P(x) = \frac{x^5}{5} + \frac{x^3}{3} + \frac{7x}{15}$$

*nhận giá trị nguyên khi $x$ là số nguyên.*

**Lời giải:** *(Của bạn Trần Lê Nam, Lớp 9CT Quảng Ngãi; Trần Bằng, CT Trưng Vương Hà Nội)*

Ta có:

$$P(x) = x + \frac{x^5 - x}{5} + \frac{x^3 - x}{3}.$$

Theo định lí nhỏ Fecma $x^5 - x \;\vdots\; 5$, $x^3 - x \;\vdots\; 3$ khi $x \in \mathbb{Z}$. Vậy $P(x) \in \mathbb{Z}$, $\forall x \in \mathbb{Z}$.

**Nhận xét:**
1. Hơn 200 bạn đã tham gia giải đúng bài toán này trong đó có nhiều bạn học lớp 6, lớp 7 chỉ sử dụng tính chất chia hết mà không cần dùng đến định lí Fecma nhỏ như: *Nguyễn Đăng Chiếu* (6M Mari Quyri Hà Nội), *Nguyễn Lê Thúy*, *Trần Thị Việt Anh*, *Phạm Thị Hương Thúy* (PTCS Hồng Bàng Hải Phòng), *Vũ Trần Cương* (7 Trần Đăng Ninh Nam Hà), *Doãn Thế Dũng*, *Nguyễn Đức Đông* (7M, Mari Quyri), *Nguyễn Anh Tuấn* (8T Chuyên Quảng Ngãi).
2. Bài toán trên là một ví dụ về một đa thức $P(x)$ với hệ số hữu tỉ (không nhất thiết là nguyên) nhận giá trị nguyên khi $x$ là số nguyên. Các bạn hãy thử chứng minh rằng nếu $P(x)$ là một đa thức bậc $n$ có tính chất như vậy thì $n!\,P(x)$ phải là một đa thức có các hệ số nguyên.

*ĐẶNG HÙNG THẮNG*

## Bài T4/207
*Cho hình bình hành $ABCD$. Qua $A$ vẽ đường thẳng sao cho cắt đường chéo $BD$ ở $P$ và cắt $DC, BC$ lần lượt ở $M, N$.*
*1) Chứng minh $\dfrac{AP}{AM} + \dfrac{AP}{AN} = 1$. $(*)$*
*2) Có hay không hệ thức $(*)$ khi đường thẳng vẽ qua $A$ cắt tia $CD, CB, DB$ lần lượt ở $M, N, P$? Vì sao?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-03-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/207: Hình bình hành ABCD với đường thẳng qua A cắt BD ở P, DC ở M, BC kéo dài ở N">
  <figcaption>Hình vẽ Bài T4/207</figcaption>
</figure>

**Lời giải:**

1) Từ $DM \parallel AB$ suy ra:

$$\frac{AP}{AM} = \frac{BP}{BD}. \tag{1}$$

Từ $AD \parallel BN$ suy ra:

$$\frac{AP}{AN} = \frac{DP}{BD}. \tag{2}$$

Cộng từng vế $(1)$ và $(2)$ ta có:

$$\frac{AP}{AM} + \frac{AP}{AN} = \frac{DP}{BD} + \frac{BP}{BD} = 1 \quad (\text{đpcm}).$$

2) *Trường hợp thứ nhất:* Điểm $B$ nằm giữa $D$ và $P$. Ta có $\widehat{DBA} < \widehat{CBA} \Rightarrow \widehat{ABP} > \widehat{ABN}$, suy ra $N$ nằm giữa $A$ và $P \Rightarrow AP > AN$.

Do đó $\dfrac{AP}{AN} > 1 \Rightarrow \dfrac{AP}{AM} + \dfrac{AP}{AN} > 1$.

*Trường hợp thứ hai:* Điểm $D$ nằm giữa $B$ và $P$ ta có $AP > AM \Rightarrow \dfrac{AP}{AM} + \dfrac{AP}{AN} > 1$.

Tóm lại không có hệ thức trên khi đường thẳng vẽ qua $A$ cắt tia $CD, CB, DB$ ở $M, N, P$.

**Nhận xét:** Giải tốt bài này có các bạn: *Mai Thanh Bình* (8M Mari Quyri), *Trần Bằng*, *Nguyễn Cảnh Nam*, *Trần Việt Bình*, *Nguyễn Anh Hoàn*, *Nguyễn Tường Minh* (9H), *Quản Diệu Linh* (8H PTCS Trưng Vương), *Trần Hải Sơn* (9A1 Giảng Võ II), *Phạm Huy Tùng* (9A THCS Bế Văn Đàn), *Nguyễn Thái Quang* (9CT Chuyên Đông Anh Hà Nội); *Vũ Huy Hoàng* (9 Lí, PTNK Hải Hưng), *Nguyễn Ngọc Đông* (9NK Thuận Thành, Hà Bắc), *Nguyễn Thị Thanh* (7T PTCS Chuyên TX Thái Bình), *Nguyễn Hồng Vũ*, *Trần Văn Thành* (9 Toán, NK Ý Yên), *Nguyễn Hồng Dung* (9T Trần Đăng Ninh, Nam Định, Nam Hà), *Lê Quang Huy* (9CT PTCSNK Thái Nguyên, Bắc Thái), *Phạm Thị Thanh Vân* (7H PTCS, Hải Phòng), *Nguyễn Minh Thanh*, *Vũ Thị Lan Hương*, *Bùi Việt Trung* (9T Lam Sơn, Thanh Hóa), *Trịnh Kim Chi* (9T NK Hà Tĩnh), *Trần Thanh Quang* (Quốc học Huế), *Trần Lê Nam* (9T Chuyên Lê Khiết), *Lê Quang Năm* (9T Chuyên Đức Phổ, Quảng Ngãi), *Vũ Đức Phú* (9T, Trường Nguyễn Du, Gò Vấp, TP Hồ Chí Minh), *Trịnh Anh Vũ* (9T Lê Quý Đôn, Long Khánh, Đồng Nai), *Nguyễn Trung Kiên* (9T Chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long).

*VŨ KIM THỦY*

## Bài T5/207
*Cho tam giác $ABC$ vuông cân đỉnh $A$. Lấy điểm $M$ tùy ý trên cạnh $AC$, kẻ tia $Ax$ vuông góc với $BM$. Gọi $H$ là giao điểm của $Ax$ với $BC$ và $K$ là điểm đối xứng với $C$ qua $H$. Kẻ tia $Ky$ vuông góc với $BM$, gọi $I$ là giao điểm của $Ky$ với $AB$. Tính $\widehat{AIM}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-03-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/207: Tam giác ABC vuông cân tại A và các đường vuông góc với BM">
  <figcaption>Hình vẽ Bài T5/207</figcaption>
</figure>

**Lời giải:** *(Dựa theo Nguyễn Minh Thanh – 9T PTTH Lam Sơn, Thanh Hóa)*

Ta có $KI \parallel HA$ (vì cùng $\perp BM$).

Trên tia đối của tia $AB$ lấy điểm $F$ sao cho $AF = AI$, ta có $CF \parallel HA \parallel KI$ (định lí Talét đảo). Suy ra $BM \perp CF$, và $\widehat{ABM} = \widehat{ACF}$ (góc có cặp cạnh tương ứng vuông góc), do đó $\triangle ABM = \triangle ACF$ (g.c.g.). Vậy $AM = AF = AI$, suy ra $\triangle IAM$ vuông cân đỉnh $A$, và $\widehat{AIM} = 45^\circ$.

**Nhận xét:** Có 154 bài giải gửi về Tòa soạn, tất cả đều giải đúng, lời giải tốt gồm có: *Nguyễn Minh Thanh* (9T PTTH Lam Sơn, Thanh Hóa), *Trần Anh Sơn* (8M – Mari Quyri Hà Nội), *Nguyễn Thị Thanh* (7 Toán – PTCS Chuyên – thị xã Thái Bình), *Mai Đình Hoàng* (9T, Trường năng khiếu Nga Sơn – Thanh Hóa), *Trần Hải Sơn* (9A, Giảng Võ II, Hà Nội), *Vũ Trần Cường* (7 Toán – PTCS Trần Đăng Ninh – Nam Định – Nam Hà), *Vũ Đức Phúc* (9 Toán, Trường Nguyễn Du – Quận Gò Vấp, TP. Hồ Chí Minh).

*ĐẶNG VIỄN*

## Bài T6/207
*Dãy $\{x_n\}$ cho bởi $x_1 = \dfrac{1}{2}$, $x_{n+1} = x_n^2 + x_n$ ($\forall n \ge 1$). Tìm phần nguyên của số:*

$$A = \frac{1}{x_1 + 1} + \frac{1}{x_2 + 1} + \dots + \frac{1}{x_{1993} + 1}.$$

**Lời giải:** *(Của nhiều bạn)* Với các giả thiết của bài ra ta sẽ tìm phần nguyên của số:

$$A(m) = \frac{1}{x_1 + 1} + \frac{1}{x_2 + 1} + \dots + \frac{1}{x_m + 1},$$

ở đây $m$ là số nguyên dương cho trước.

Với $m = 1$ ta có:

$$A(1) = \frac{1}{x_1 + 1} = \frac{2}{3} \Rightarrow [A(1)] = 0.$$

Xét $m \ge 2$. Từ giả thiết dễ thấy $x_n > 0$, $\forall n \in \mathbb{N}^*$.

Do đó:

$$A(m) \ge \frac{1}{x_1 + 1} + \frac{1}{x_2 + 1} = \frac{2}{3} + \frac{4}{7} > 1. \tag{1}$$

Mặt khác, do $x_{n+1} = x_n^2 + x_n \Leftrightarrow \dfrac{1}{x_n + 1} = \dfrac{1}{x_n} - \dfrac{1}{x_{n+1}}$ (vì $x_n > 0$), $\forall n \ge 1$, nên:

$$A(m) = \frac{1}{x_1} - \frac{1}{x_2} + \frac{1}{x_2} - \frac{1}{x_3} + \dots + \frac{1}{x_m} - \frac{1}{x_{m+1}} = \frac{1}{x_1} - \frac{1}{x_{m+1}} = 2 - \frac{1}{x_{m+1}} < 2 \quad (\text{do } x_{m+1} > 0). \tag{2}$$

Từ $(1)$ và $(2) \Rightarrow [A(m)] = 1$.

Tóm lại:

$$[A(m)] = \begin{cases} 0 & \text{nếu } m = 1 \\ 1 & \text{nếu } m \ge 2. \end{cases}$$

Từ đó, $[A] = [A(1993)] = 1$.

**Nhận xét:**
1. Có rất nhiều bạn gửi lời giải cho bài toán. Chỉ có hai bạn (một ở Thái Bình và một ở khối PTCT ĐHTH Hà Nội) cho lời giải sai.
2. Các bạn có lời giải tốt:
   - *THCS:* Trần Thị Ngọc Hải, Trần Lê Nam, Nguyễn Thị Như Quỳnh (9T Trường Chuyên Lê Khiết, Quảng Ngãi), Phạm Anh Tuấn (9T, Lam Sơn, Thanh Hóa), Phạm Huy Tùng (9A, Bế Văn Đàn, Hà Nội), Mai Thanh Bình (8M, PTDL Marie Curie, Hà Nội).
   - *THCB:* Trương Thuận (PTTH Cà Mau, Minh Hải), Trần Văn Đạt (PTTH Phan Rang), Võ Thị Lan, Võ Thị Ly (PTTH Lương Văn Chánh, Tuy Hòa, Phú Yên); Đỗ Khoa Hiệp, Phan Hoàng Việt, Nguyễn Minh Thọ (Quốc học, Quy Nhơn, Bình Định), Nguyễn Thị Hải Yến (Quốc học Huế); Nguyễn Anh Văn (B) (Lê Quý Đôn, Nha Trang); Võ Quốc Hùng, Nguyễn Chí Linh, Phạm Công Thiện (Trường Chuyên Lê Khiết, Quảng Ngãi); Đào Thị Thiên Hương, Hồ Văn Thảo (PTTH Đông Hà, Quảng Trị); Nguyễn Thị Quỳnh Hoa, Lê Anh Tuấn, Thái Anh Vũ (PTNK Hà Tĩnh); Nguyễn Xuân Tương, Kiều Văn Tỵ (PTCT ĐHSP Vinh); Nguyễn Việt Bắc, Lê Huy Khanh (PTTH Phan Bội Châu, Nghệ An); Trần Thị Khuê, Đinh Trường Sơn, Trần Vinh Thu, Trịnh Hữu Trung, Nhữ Quý Thơ, Phạm Minh Tuấn (PTTH Lam Sơn, Thanh Hóa); Vũ Đức Sơn, Đinh Văn Tâm (PTTH Lương Văn Tụy, Ninh Bình); Phạm Thành Nam (PTTH Nam Ninh, Nam Hà), Trần Đức Quyền (PTTH Lê Hồng Phong, Nam Hà); Lê Văn Mạnh, Hoàng Văn Thụ (Hòa Bình); Nguyễn Công Hiệu (PTTH Nguyễn Du, Thanh Oai, Hà Tây); Trần Nguyên Ngọc, Nguyễn Ngọc Tân (PTCT ĐHTH Hà Nội); Nguyễn Hải Anh (PTTH Yên Hòa, Hà Nội); Nguyễn Sĩ Đăng, Đặng Thanh Hà (PTCT ĐHSP I Hà Nội); Trần Thái Hoàng, Vũ Huy Phương, Đỗ Thế Tài (PTNK Hải Hưng); Nguyễn Đình Toàn (PTNK Hà Bắc), Ngô Đức Duy, Phạm Đình Trường (PTTH Trần Phú, Hải Phòng); Tạ Hải Anh, Trịnh Xuân Mạnh, Lê Quang Minh (PTNK Bắc Thái) và Nguyễn Long Quỳnh (PTTH Chuyên Lạng Sơn).
3. Bài toán đã được nhiều bạn học sinh THCS tham gia giải và hầu hết các bạn cho lời giải đúng.

*NGUYỄN KHẮC MINH*

## Bài T7/207
*Giải phương trình:*

$$a\cdot\frac{9x^8 + 84x^6 + 126x^4 + 36x^2 + 1}{x^8 + 36x^6 + 126x^4 + 84x^2 + 9} + x\cdot\frac{9a^8 + 84a^6 + 126a^4 + 36a^2 + 1}{a^8 + 36a^6 + 126a^4 + 84a^2 + 9} = 0.$$

**Lời giải:** *(Của bạn Đặng Thanh Hà, 11A ĐHSP Hà Nội)*

Đặt:

$$f(x) = \frac{9x^8 + 84x^6 + 126x^4 + 36x^2 + 1}{x^8 + 36x^6 + 126x^4 + 84x^2 + 9}.$$

Ta thấy:

$$x - f(x) = \frac{(x - 1)^9}{x^8 + 36x^6 + 126x^4 + 84x^2 + 9}, \qquad x + f(x) = \frac{(x + 1)^9}{x^8 + 36x^6 + 126x^4 + 84x^2 + 9}.$$

Phương trình đã cho có dạng:

$$\begin{aligned}
a f(x) + x f(a) = 0 &\Leftrightarrow (a - f(a))(x - f(x)) = (a + f(a))(x + f(x)) \\
&\Leftrightarrow (a - 1)^9 (x - 1)^9 = (a + 1)^9 (x + 1)^9 \\
&\Leftrightarrow (a - 1)(x - 1) = (a + 1)(x + 1) \\
&\Leftrightarrow x = -a.
\end{aligned}$$

**Đáp số:** $x = -a$.

**Nhận xét:**
1. Nhiều bạn có lời giải đúng như *Đinh Trường Sơn* (10T Lam Sơn Thanh Hóa), *Lê Hà Khương* (11T Quảng Ngãi), *Phạm Minh Phương* (ĐHSP 1), *Thái Minh Hoàng* (11T, Vĩnh Long), *Phạm Tuấn Anh* (ĐHSP Vinh), *Nguyễn Xuân Thắng* (11T, Đông Hà, Quảng Trị)... Tuy nhiên, lời giải trên đây của bạn Thanh Hà là gọn ghẽ và sáng sủa nhất.
2. Có một số bạn giải như sau: đặt $g(x) = \dfrac{f(x)}{x}$. Rõ ràng $g(x)$ là hàm lẻ. Phương trình đã cho có dạng $g(x) = -g(a) = g(-a)$. Suy ra $x = -a$. Một sai lầm cơ bản. Yêu cầu của bài là tìm tất cả các nghiệm của phương trình chứ không phải là đoán nhận một nghiệm của phương trình.

*ĐẶNG HÙNG THẮNG*

## Bài T8/207
*Chứng minh rằng:*

$$\frac{1}{1 + \cos 2x} + \frac{1}{1 + \cos 4x} + \frac{1}{1 - \cos 6x} > 2.$$

**Lời giải:** *(Dựa theo Nguyễn Thái Hà – $A_0 11$ ĐHTH Hà Nội)*

Đặt:

$$\begin{aligned}
P &= \cos 4x + \cos 2x - \cos 6x = 1 - 2\sin^2 2x - 2\sin 4x\sin 2x \\
&= \frac{3}{2} - \frac{1}{2}(\sin^2 4x + \cos^2 4x) - 2\sin^2 2x - 2\sin 4x\sin 2x \\
&= \frac{3}{2} - \frac{1}{2}(\sin 4x + 2\sin 2x)^2 - \frac{1}{2}\cos^2 4x.
\end{aligned}$$

Suy ra $P \le \dfrac{3}{2}$.

Nếu xảy ra dấu «$=$» thì $P = \dfrac{3}{2}$ $(1)$, đồng thời $\cos 4x = 0$ và $\sin 4x + 2\sin 2x = 0$, suy ra $2\sin 2x = -\sin 4x$. Do đó:

$$P = \cos 2x - \cos 6x = 2\sin 4x\sin 2x = -\sin^2 4x = -(1 - \cos^2 4x) = -1,$$

mâu thuẫn với $(1)$. Vậy $P < \dfrac{3}{2}$.

Đặt $a = 1 + \cos 4x$, $b = 1 + \cos 2x$, $c = 1 - \cos 6x$, ta có $a, b, c \ge 0$. Mà $a, b, c \neq 0$ (để vế trái có nghĩa), nên $a, b, c > 0$, và $0 < a + b + c = P + 3 < \dfrac{9}{2}$. Vậy:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a + b + c} > 2 \quad (\text{đpcm}).$$

**Nhận xét:** Có 132 bài giải gửi tới tòa soạn, tất cả đều giải đúng. Lời giải tốt gồm có: *Nguyễn Thái Hà* ($A_0 11$, ĐHTH Hà Nội), *Vũ Đức Sơn* (11 Toán – PTTH Lương Văn Tụy – Ninh Bình), *Nguyễn Long Quỳnh* (12 CT PTTH chuyên Lạng Sơn), *Võ Hoàng Trung* (12A, PTTH chuyên Trà Vinh), *Nguyễn Thị Hải Yến* (11CT, PTTH Quốc học Huế), *Doãn Trung Tùng* (10A, ĐHSPHN I).

*ĐẶNG VIỄN*

## Bài T9/207
*Gọi $l_a, l_b, l_c$ là độ dài các đường phân giác trong của các góc $A, B, C$ và $r, R$ là bán kính các đường tròn nội tiếp và ngoại tiếp của một tam giác $ABC$. Chứng minh rằng:*

$$\frac{2}{R} \le \frac{1}{l_a} + \frac{1}{l_b} + \frac{1}{l_c} \le \frac{1}{r}. \tag{*}$$

**Lời giải:** *(Dựa theo lời giải của Phạm Công Thiện, lớp 11 Toán trường chuyên Lê Khiết, Quảng Ngãi)*

Gọi $h_i, l_i, m_i$ lần lượt là độ dài đường cao, phân giác và trung tuyến xuất phát từ đỉnh $A_i$ của tam giác $A_1 A_2 A_3$, thế thì ta có bất đẳng thức kép sau đây (dễ dàng chứng minh): $h_i \le l_i \le m_i$ ($i = 1, 2, 3$).

Từ đó suy ra:

$$\frac{1}{m_a} + \frac{1}{m_b} + \frac{1}{m_c} \le \frac{1}{l_a} + \frac{1}{l_b} + \frac{1}{l_c} \le \frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}. \tag{1}$$

Ta có:

$$\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c} = \frac{a + b + c}{2S} = \frac{2p}{2S} = \frac{1}{r}. \tag{2}$$

Vì vậy, chỉ còn phải chứng minh bất đẳng thức sau:

$$\frac{2}{R} \le \frac{1}{m_a} + \frac{1}{m_b} + \frac{1}{m_c}. \tag{3}$$

Theo công thức tính đường trung tuyến, ta có hệ thức:

$$4(m_a^2 + m_b^2 + m_c^2) = 3(a^2 + b^2 + c^2)$$

($a, b, c$ và $S$ là độ dài các cạnh và diện tích của tam giác $ABC$). Sử dụng bất đẳng thức Côsi, dễ dàng thu được các bất đẳng thức:

$$\frac{1}{m_a} + \frac{1}{m_b} + \frac{1}{m_c} \ge \frac{9}{m_a + m_b + m_c}, \tag{4}$$

$$(m_a + m_b + m_c)^2 \le 3(m_a^2 + m_b^2 + m_c^2) = \frac{9}{4}(a^2 + b^2 + c^2). \tag{5}$$

Theo công thức Lépnit, ta có hệ thức:

$$MA^2 + MB^2 + MC^2 = GA^2 + GB^2 + GC^2 + 3MG^2 = \frac{1}{3}(a^2 + b^2 + c^2) + 3MG^2 \quad (\forall M).$$

Cho $M$ trùng với tâm $O$ đường tròn ngoại tiếp tam giác $ABC$, ta được:

$$OA^2 + OB^2 + OC^2 = \frac{1}{3}(a^2 + b^2 + c^2) + 3OG^2.$$

Từ đó suy ra:

$$a^2 + b^2 + c^2 \le 9R^2. \tag{6}$$

Từ $(5)$ và $(6)$ ta được:

$$m_a + m_b + m_c \le \frac{9}{2} R. \tag{7}$$

Do đó, từ $(4)$ và $(7)$ ta thu được bất đẳng thức $(3)$. Cuối cùng, từ $(1)$, $(2)$ và $(3)$ ta được các bất đẳng thức $(*)$ cần tìm.

**Nhận xét:** Có đến 140 bạn tham gia giải bài toán này, điều đó chứng tỏ đa số các bạn đã sử dụng thành thạo công cụ bất đẳng thức đại số áp dụng vào hình học. Tuy nhiên, rất nhiều bạn đưa ra các bất đẳng thức hoặc các hệ thức lượng giác trong tam giác mà không chứng minh. Thậm chí có bạn chứng minh bất đẳng thức đầu tiên $\left(\dfrac{2}{R} \le \dfrac{1}{l_a} + \dfrac{1}{l_b} + \dfrac{1}{l_c}\right)$ đã phải sử dụng đến 2 hoặc ba bất đẳng thức lượng giác trong tam giác, hoặc phải sử dụng công cụ mạnh hơn như tính chất của hàm lồi, hàm lõm. Đó là điều nên tránh, vạn bất đắc dĩ mới cầu cứu đến các kiến thức cao xa ngoài kiến thức cơ bản được trình bày trong SGK. Đặc biệt nên tránh việc giải bài toán này lại chuyển về một bài toán khác mà không trình bày lời giải bài toán đó.

Bài này có rất nhiều cách giải. Để chứng minh bất đẳng thức đầu tiên, nhiều bạn đã chứng minh hoặc sử dụng hệ thức tính đường phân giác: $l_a = \dfrac{2bc}{b + c}\cos\dfrac{A}{2}$, v.v... Tiếp đó, để đánh giá đại lượng $\dfrac{1}{l_a} + \dfrac{1}{l_b} + \dfrac{1}{l_c}$ đưa về $l_a \le 2R\cos^2\dfrac{A}{2}$, v.v... từ đó suy ra:

$$l_a + l_b + l_c \le R(3 + \cos A + \cos B + \cos C)$$

và chứng minh bất đẳng thức $\cos A + \cos B + \cos C \le \dfrac{3}{2}$.

Có cả cách giải chỉ sử dụng kiến thức hình học bậc PTCS:
- Trước hết, chứng minh $h_i \le l_i \le m_i$ ($i = a, b, c$).
- Bất đẳng thức thứ hai chứng minh dễ dàng nhờ $h_i \le l_i$ và $(2)$ ở trên.
- Từ $l_a \le m_a$ suy ra ngay:

$$\frac{R}{l_a} \ge \frac{R}{m_a} \ge \frac{AM - OM}{AM} = 1 - \frac{S(OBC)}{S(ABC)},$$

trong đó $M$ là trung điểm cạnh $BC$, còn $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Cùng với hai bất đẳng thức tương tự ta được $R\left(\dfrac{1}{m_a} + \dfrac{1}{m_b} + \dfrac{1}{m_c}\right) \ge 2$. Phải xét cả trường hợp tam giác $ABC$ có góc tù, chứng minh mới hoàn chỉnh. Các bạn sau đây có lời giải gọn theo hướng chứng minh này: *Hoàng Sao Đỏ* (10T Lam Sơn, Thanh Hóa), *Đỗ Hồng Sơn* (9T Lam Sơn, Thanh Hóa), *Kiều Văn Tỵ* (11CT, ĐHSP Vinh), *Phạm Tuấn Anh* (10CT, ĐHSP Vinh), đặc biệt *Nguyễn Ngọc Hưng* (lớp 10T, Lam Sơn Thanh Hóa) có lời giải hoàn chỉnh hơn cả.

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/207
*Giả sử $r$ và $R$ lần lượt là bán kính các mặt cầu nội tiếp và ngoại tiếp một tứ diện có thể tích $V$. Chứng minh rằng:*

$$8R^2 r \ge 3\sqrt{3}\,V.$$

*Khi nào thì đạt được đẳng thức?*

**Lời giải:** Gọi $O, G$ lần lượt là tâm mặt cầu ngoại tiếp và trọng tâm của tứ diện $ABCD$ có độ dài các cạnh: $BC = a$, $DA = a'$, $CA = b$, $DB = b'$, $AB = c$, $DC = c'$; $S_a, S_b, S_c, S_d$ và $S$ lần lượt là diện tích các mặt đối diện với các đỉnh $A, B, C, D$ và diện tích toàn phần của tứ diện. Ta có:

$$4\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}. \tag{1}$$

Bình phương vô hướng hai vế của $(1)$ và để ý rằng $2\overrightarrow{OA}\cdot\overrightarrow{OB} = 2R^2 - AB^2$ ta được:

$$16OG^2 = 4R^2 + \sum (2R^2 - AB^2) = 16R^2 - (a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2). \tag{2}$$

Từ $(2)$, ta được bất đẳng thức $16R^2 \ge a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2$, hay là:

$$32R^2 \ge 2(a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2). \tag{3}$$

Nhưng, trong tam giác $ABC$ ta có bất đẳng thức quen thuộc:

$$a^2 + b^2 + c^2 \ge 4S_d\sqrt{3}. \tag{4}$$

Trong các mặt khác của tứ diện $ABCD$ ta được các bất đẳng thức tương tự, cộng vế đối vế 4 bất đẳng thức có dạng $(4)$ ta thu được:

$$2(a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2) \ge 4S\sqrt{3}. \tag{5}$$

Từ $(3)$ và $(5)$ suy ra:

$$8R^2 \ge S\sqrt{3}. \tag{6}$$

Thay $S = \dfrac{3V}{r}$ vào $(6)$, ta được bất đẳng thức cần tìm:

$$8R^2 r \ge 3\sqrt{3}\,V.$$

Dấu đẳng thức xảy ra khi và chỉ khi tứ diện $ABCD$ là tứ diện đều.

*Chú ý:* Có thể chứng minh bất đẳng thức $(4)$ như sau: Gọi $M$ là trung điểm của cạnh $BC$, ta có:

$$\begin{aligned}
S_d = S(ABC) &\le \frac{1}{2} BC \cdot AM = \frac{\sqrt{3}}{4}\left(\frac{2}{\sqrt{3}} AM\right) BC \le \frac{\sqrt{3}}{8}\left[\left(\frac{2}{\sqrt{3}} AM\right)^2 + BC^2\right] \\
&= \frac{\sqrt{3}}{8}\left(\frac{4}{3} AM^2 + BC^2\right) = \frac{\sqrt{3}}{8}\left[\frac{1}{3}(2AB^2 + 2AC^2 - BC^2) + BC^2\right] \\
&= \frac{1}{4\sqrt{3}}(AB^2 + AC^2 + BC^2),
\end{aligned}$$

hay là $BC^2 + CA^2 + AB^2 \ge 4\sqrt{3}\,S_d(\triangle ABC)$.

**Nhận xét:** Có 22 bạn tham gia giải bài toán trên. Một số bạn chưa biết sử dụng công cụ véctơ để chứng minh hệ thức $(2)$, rồi từ đó suy ra bất đẳng thức $(3)$ thành thử lời giải khá dài dòng. Nhiều bạn sử dụng bất đẳng thức $(4)$ trong tam giác, thậm chí có bạn sử dụng cả hệ thức

$$GA^2 + GB^2 + GC^2 + GD^2 = \frac{1}{4}(a^2 + a'^2 + b^2 + b'^2 + c^2 + c'^2)$$

mà không chứng minh gì cả. Đó là điều nên tránh.

Các bạn sau đây có lời giải tốt hơn cả: *Tạ Hải Anh* (Toán năng khiếu Bắc Thái), *Nguyễn Xuân Thắng* (11T Đông Hà, Quảng Trị), *Phan Hoàng Việt* (12A, Quốc học Quy Nhơn), *Vũ Đức Sơn* (11 Toán PTTH Lương Văn Tụy Ninh Bình), *Phạm Huy Tùng* (THCS Bế Văn Đàn, Hà Nội).

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/207
*Trên đường có 4 xe chạy: xe ô tô (1), xe môtô (2), xe babêta (3) và xe đạp (4). Bốn xe cùng bắt đầu chạy thẳng đều với vận tốc riêng. Xe (1) đuổi kịp xe (3) (chuyển động cùng chiều) sau 12 giờ chạy, gặp xe (4) (chạy ngược chiều) sau 16 giờ chạy. Còn xe (2) gặp xe (3) sau 17 giờ chạy, đuổi kịp xe (4) sau 18 giờ chạy. Hỏi xe (4) gặp xe (3) khi nào?*

**Hướng dẫn:** Có thể giải bằng phương pháp đồ thị hoặc bằng cách áp dụng công thức đường đi dựa vào quãng đường mà hai xe đi được khi đuổi kịp nhau, chọn gốc thời gian là lúc xe (1) đuổi kịp xe (3). Dùng phương pháp thứ hai sẽ thuận tiện hơn về mặt tính toán. Kết quả tính toán cho thấy: xe đạp gặp xe máy lúc 15 giờ 20 phút.

**Nhận xét:** Em *Võ Thanh Tùng* (10 chuyên Toán PTTH Quốc học Huế) đã có lời giải tốt và đúng.

*M.T.*

## Bài L2/207
*Cho mạch điện vẽ bên, với nguồn $(E, r)$ có hiệu suất $H = 0{,}9$, nguồn $(E_0, r_0)$ có hiệu suất $H_0 = 0{,}8$, ngọn đèn $R_4$ không sáng.*
- *Tính $r$ và $r_0$.*
- *$I_0$ bằng mấy lần $I$?*
- *$E_0$ bằng mấy lần $E$?*
- *Công suất $P_2$ của đèn (2) và $P_3$ của đèn (3) bằng mấy lần $P_1$ của đèn (1)?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/211/figures/fig-03-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/207 gồm hai nguồn (E, r), (E0, r0) và 4 đèn R1, R2, R3, R4">
  <figcaption>Sơ đồ mạch điện Bài L2/207</figcaption>
</figure>

**Hướng dẫn:** Viết công thức định luật Ôm cho các đoạn mạch $ACB$, $ADB$, $CAD$ và $CBD$ và áp dụng công thức $H = \dfrac{U}{E}$, $H_0 = \dfrac{U_0}{E_0}$ suy ra:

$$r = 3\,\Omega, \quad r_0 = 8\,\Omega; \quad I_0 = \frac{3}{4} I; \quad E_0 = E; \quad P_2 = 32 P_1 \text{ và } P_3 = 27 P_1.$$

**Nhận xét:** Các em có lời giải đúng: *Đỗ Khánh Ninh* (11b5, PTTH Uông Bí, Quảng Ninh); *Nguyễn Đình Thịnh* (10CL, PTTH Phan Bội Châu, Vinh, Nghệ An); *Lê Thanh Tâm* (11CL, THCB Lê Quý Đôn, Hà Đông, Hà Tây); *Nguyễn Ngọc Kiên* (10A PTT chuyên, Thái Bình); *Nguyễn Thành Đạt* (11 Lí, PTTH Đào Duy Từ, Quảng Bình); *Hoàng Cao Thạch* (11 Toán, PTTH Đào Duy Từ, Quảng Bình).

*OK*
