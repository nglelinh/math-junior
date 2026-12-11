---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 273)"
slug: "10-giai-bai-ky-truoc-273"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 277
month: "07"
year: 2000
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/277/10-giai-bai-ky-truoc-273/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/273

*Tìm tất cả các cặp số nguyên dương $a, b$ sao cho $\dfrac{a^2 - 2}{ab + 2}$ là số nguyên.*

**Lời giải.** *(theo Nguyễn Tiến Dũng, $8^2$, THCS Mỹ Hóa, Bến Tre).*

Dễ thấy không có cặp số nguyên dương $(a, b)$ nào mà $a = 1$ thỏa mãn đề bài. Do đó phải có $a \ge 2$.

Từ giả thiết suy ra:

$$\begin{aligned}
(a^2 - 2) \;\vdots\; (ab + 2) &\Rightarrow b(a^2 - 2) \;\vdots\; (ab + 2) \\
&\Rightarrow a(ab + 2) - 2(a + b) \;\vdots\; (ab + 2) \\
&\Rightarrow 2(a + b) \;\vdots\; (ab + 2) \\
&\Rightarrow 2(a + b) = k(ab + 2) \quad (k \in \mathbb{N}^*).
\end{aligned}$$

- Nếu $k = 1$, ta có: $2(a + b) = ab + 2 \Leftrightarrow (a - 2)(b - 2) = 2$. Do $a - 2 \ge 0$ và $b - 2 \ge 0$ nên chỉ xảy ra $\begin{cases} a = 3 \\ b = 4 \end{cases}$ hoặc $\begin{cases} a = 4 \\ b = 3 \end{cases}$. Thử lại thấy chỉ có $a = 4$ và $b = 3$ là thỏa mãn đề bài.
- Nếu $k \ge 2$ ta có: $2(a + b) = k(ab + 2) \ge 2(ab + 2) \Rightarrow a + b \ge ab + 2 \Rightarrow (a - 1)(b - 1) + 1 \le 0$, điều này không xảy ra.

Vậy chỉ có cặp số $(a, b) = (4, 3)$ thỏa mãn đề bài.

**Nhận xét.** Rất nhiều bạn có lời giải đúng. — *TỐ NGUYÊN*

## Bài T2/273

*Giải phương trình $5x^5 + 5ax^3 + a^2x + 5b = 0$, trong đó $a, b$ là các số cho trước và $a \ge 0$.*

**Lời giải.** Đặt $x = u + v$ thì $x^5 = (u + v)^5$:

$$\begin{aligned}
x^5 &= u^5 + v^5 + 5uv(u^3 + v^3) + 10u^2v^2(u + v) \\
&= u^5 + v^5 + 5uv\left[(u + v)^3 - 3uv(u + v)\right] + 10u^2v^2(u + v) \\
&= u^5 + v^5 + 5uvx^3 - 15u^2v^2x + 10u^2v^2x \\
\Rightarrow x^5 &- 5uvx^3 + 5u^2v^2x - (u^5 + v^5) = 0.
\end{aligned}$$

Thử tìm $u, v$ thỏa mãn:

$$\begin{cases} -5uv = a \\ -(u^5 + v^5) = b \end{cases} \Leftrightarrow \begin{cases} uv = -\dfrac{a}{5} \\ u^5 + v^5 = -b \end{cases} \Leftrightarrow \begin{cases} u^5v^5 = \dfrac{-a^5}{5^5} \\ u^5 + v^5 = -b \end{cases}$$

Do đó $u^5, v^5$ là hai nghiệm của phương trình:

$$t^2 + bt - \left(\frac{a}{5}\right)^5 = 0.$$

Ta có $\Delta_t = b^2 + 4\left(\dfrac{a}{5}\right)^5 \ge 0$ vì $a \ge 0$ nên:

$$t_{1,2} = \frac{1}{2}\left(-b \pm \sqrt{b^2 + 4\left(\frac{a}{5}\right)^5}\right) = -\frac{b}{2} \pm \sqrt{\left(\frac{b}{2}\right)^2 + \left(\frac{a}{5}\right)^5}.$$

Suy ra:

$$x = x_0 = u + v = \sqrt[5]{-\frac{b}{2} + \sqrt{\left(\frac{b}{2}\right)^2 + \left(\frac{a}{5}\right)^5}} + \sqrt[5]{-\frac{b}{2} - \sqrt{\left(\frac{b}{2}\right)^2 + \left(\frac{a}{5}\right)^5}}$$

là nghiệm của phương trình đã cho.

Ta chứng minh $x = x_0$ là nghiệm duy nhất. Thật vậy, nếu $x > x_0 \Rightarrow x^5 > x_0^5;\; x^3 > x_0^3;\; x > x_0 \Rightarrow 5x^5 + 5ax^3 + a^2x + 5b > 5x_0^5 + 5ax_0^3 + a^2x_0 + 5b = 0$. Nếu $x < x_0$ thì các bất đẳng thức trên cùng đổi chiều nên cũng không thỏa mãn.

Tóm lại phương trình luôn có nghiệm duy nhất $x = x_0$.

**Nhận xét.** 1) Nhiều bạn đưa ngay ra biểu thức $x_0$ và chứng minh $x = x_0$ là nghiệm duy nhất. Lời giải trên đã trình bày cách tìm ra $x_0$. 2) Một số bạn biện luận quá nhiều trường hợp và dẫn đến kết luận sai (xem phương trình ẩn $a$: $xa^2 + 5x^3a + 5x^5 + 5b = 0$ rồi nhầm rằng cả hai nghiệm $a_1, a_2 > 0$). 3) Các bạn có lời giải tốt: Hoàng Ngọc Minh (Phú Thọ); Nguyễn Thành Nam, Phạm Thành Trung (Hải Dương). — *LÊ THỐNG NHẤT*

## Bài T3/273

*Tìm giá trị nhỏ nhất của biểu thức $x^2 + 3x + y^2 + 3y + \dfrac{9}{x^2 + y^2 + 1}$ trong đó $x, y$ là các số dương thỏa mãn $xy = 1$.*

**Lời giải.** *(của bạn Nguyễn Văn Thanh, 8A, THCS Lê Quý Đôn và nhiều bạn khác).*

Đặt $A = x^2 + 3x + 3y + y^2 + \dfrac{9}{x^2 + y^2 + 1}$. Áp dụng bất đẳng thức Côsi ta có:

$$\begin{aligned}
A &= (x^2 + y^2 + 1) + \frac{9}{x^2 + y^2 + 1} + 3x + 3y - 1 \\
&\ge 4\sqrt[4]{(x^2 + y^2 + 1) \cdot \frac{9}{x^2 + y^2 + 1} \cdot 3x \cdot 3y} - 1 \\
&= 4\sqrt[4]{81xy} - 1 = 12 - 1 = 11.
\end{aligned}$$

Đẳng thức đạt được khi và chỉ khi $x^2 + y^2 + 1 = \dfrac{9}{x^2 + y^2 + 1} = 3x = 3y \Leftrightarrow x = y = 1$.

Vậy giá trị nhỏ nhất của $A$ là $11$, tương ứng với giá trị $x = y = 1$.

**Nhận xét.** Phần lớn các bạn giải đều đúng và ngắn gọn như trên, có một vài bạn quên không phát biểu giá trị nhỏ nhất của biểu thức. — *VŨ ĐÌNH HÒA*

## Bài T4/273

*Cho tam giác $ABC$ và hai điểm phân biệt $M, N$ nằm bên trong nó. Các tia $AM$ và $AN$ cắt $BC$ tại $A_1$ và $A_2$ tương ứng. Các tia $BM$ và $BN$ cắt $CA$ tại $B_1$ và $B_2$ tương ứng. Các tia $CM$ và $CN$ cắt $AB$ tại $C_1$ và $C_2$ tương ứng. Gọi $D, E, F$ lần lượt là giao điểm của $AA_1$ và $B_1C_1$, $BB_1$ và $C_1A_1$, $CC_1$ và $A_1B_1$. Gọi $P, Q, R$ lần lượt là giao điểm của $AA_2$ và $BB_1$, $BB_2$ và $CC_1$, $CC_2$ và $AA_1$. Chứng minh rằng:*

a) $\dfrac{AM}{MD} + \dfrac{BM}{ME} + \dfrac{CM}{MF} \ge 12$.

b) $\dfrac{AP}{PA_2} + \dfrac{BQ}{QB_2} + \dfrac{CR}{RC_2} \ge 6$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/t4-273-tam-giac.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/273">
</figure>

**Lời giải.** a) Đường thẳng qua $A$ song song với $B_1C_1$ cắt tia $BB_1$ tại $H$, cắt tia $CC_1$ tại $K$. Áp dụng định lí Talet ta có:

$$\frac{AM}{MD} = \frac{MK}{MC_1} = \frac{KH}{B_1C_1} = \frac{KA}{B_1C_1} + \frac{AH}{B_1C_1} = \frac{AC}{CB_1} + \frac{AB}{BC_1} = 2 + \frac{AB_1}{CB_1} + \frac{AC_1}{BC_1} \qquad (1)$$

Tương tự ta có:

$$\frac{BM}{ME} = 2 + \frac{BA_1}{CA_1} + \frac{BC_1}{AC_1} \qquad (2)$$
$$\frac{CM}{MF} = 2 + \frac{CA_1}{BA_1} + \frac{CB_1}{AB_1} \qquad (3)$$

Cộng theo từng vế (1), (2), (3) được:

$$\frac{AM}{MD} + \frac{BM}{ME} + \frac{CM}{MF} = 6 + \left(\frac{AB_1}{CB_1} + \frac{CB_1}{AB_1}\right) + \left(\frac{AC_1}{BC_1} + \frac{BC_1}{AC_1}\right) + \left(\frac{BA_1}{CA_1} + \frac{CA_1}{BA_1}\right) \ge 12$$

do áp dụng BĐT $\dfrac{a}{b} + \dfrac{b}{a} \ge 2$.

Đẳng thức xảy ra khi $\dfrac{AB_1}{CB_1} = \dfrac{CB_1}{AB_1}$, $\dfrac{AC_1}{BC_1} = \dfrac{BC_1}{AC_1}$, $\dfrac{BA_1}{CA_1} = \dfrac{CA_1}{BA_1} \Leftrightarrow AB_1 = CB_1, AC_1 = BC_1, BA_1 = CA_1 \Leftrightarrow M$ là trọng tâm $\triangle ABC$.

b) Đường thẳng qua $A$ song song với $BC$ cắt tia $BB_1$ tại $S$. Áp dụng định lí Talet ta có:

$$\frac{AP}{PA_2} = \frac{AS}{BA_2} = \frac{AS}{BC} \cdot \frac{BC}{BA_2} = \frac{AB_1}{CB_1}\left(\frac{BA_2 + CA_2}{BA_2}\right) = \frac{AB_1}{CB_1} + \frac{AB_1}{CB_1} \cdot \frac{CA_2}{BA_2} \qquad (4)$$

Tương tự ta có:

$$\frac{BQ}{QB_2} = \frac{BC_1}{AC_1} + \frac{BC_1}{AC_1} \cdot \frac{AB_2}{CB_2} \qquad (5)$$
$$\frac{CR}{RC_2} = \frac{CA_1}{BA_1} + \frac{CA_1}{BA_1} \cdot \frac{BC_2}{AC_2} \qquad (6)$$

Cộng theo từng vế (4), (5), (6) được:

$$\begin{aligned}
\frac{AP}{PA_2} + \frac{BQ}{QB_2} + \frac{CR}{RC_2} &= \left(\frac{AB_1}{CB_1} + \frac{BC_1}{AC_1} + \frac{CA_1}{BA_1}\right) + \left(\frac{AB_1}{CB_1} \cdot \frac{CA_2}{BA_2} + \frac{BC_1}{AC_1} \cdot \frac{AB_2}{CB_2} + \frac{CA_1}{BA_1} \cdot \frac{BC_2}{AC_2}\right) \\
&\ge 3\sqrt[3]{\frac{AB_1}{CB_1} \cdot \frac{BC_1}{AC_1} \cdot \frac{CA_1}{BA_1}} + 3\sqrt[3]{\frac{AB_1 \cdot BC_1 \cdot CA_1}{CB_1 \cdot AC_1 \cdot BA_1} \cdot \frac{AB_2 \cdot BC_2 \cdot CA_2}{CB_2 \cdot AC_2 \cdot BA_2}} \qquad (7)
\end{aligned}$$

do áp dụng BĐT Côsi.

Ta thấy:

$$\frac{AB_1}{CB_1} \cdot \frac{BC_1}{AC_1} \cdot \frac{CA_1}{BA_1} = \frac{S_{ABM}}{S_{CBM}} \cdot \frac{S_{CBM}}{S_{CAM}} \cdot \frac{S_{CAM}}{S_{ABM}} = 1 \qquad (8)$$

Tương tự $\dfrac{AB_2}{CB_2} \cdot \dfrac{BC_2}{AC_2} \cdot \dfrac{CA_2}{BA_2} = 1 \quad (9)$.

Thay thế (8), (9) vào (7) được $\dfrac{AP}{PA_2} + \dfrac{BQ}{QB_2} + \dfrac{CR}{RC_2} \ge 6$.

Đẳng thức xảy ra khi $\dfrac{AB_1}{CB_1} = \dfrac{BC_1}{AC_1} = \dfrac{CA_1}{BA_1}$ và $\dfrac{AB_2}{CB_2} = \dfrac{BC_2}{AC_2} = \dfrac{CA_2}{BA_2}$, đồng thời có (8), (9) nên lúc đó $M, N$ đều trùng với trọng tâm của $\triangle ABC$.

**Nhận xét.** 1) Một số bạn đã chứng minh $\dfrac{AM}{MA_1} \cdot \dfrac{BM}{MB_1} \cdot \dfrac{CM}{MC_1} \ge 8$ từ đó suy ra BĐT ở (a). 2) Câu (b) chính là trường hợp tổng quát của bài toán 4 do Jack Garfunkel nêu ra, đã đăng ở trang 8 THTT số 266 (8/1999). 3) Tòa soạn tuyên dương 21 bạn có lời giải tốt đến từ Yên Bái, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Nam Định, Nghệ An, Thừa Thiên – Huế, Quảng Ngãi, Khánh Hòa, Đồng Tháp. — *VIỆT HẢI*

## Bài T5/273

*Trên mặt phẳng cho hai điểm cố định $M, N$ và tam giác $ABC$ có $BC < MN$ và $\angle BAC < 90^\circ$. Cho tam giác $ABC$ chuyển động trượt trên mặt phẳng sao cho độ dài ba cạnh $AB, BC, CA$ không đổi, đường thẳng $AB$ đi qua $M$ và đường thẳng $AC$ đi qua $N$. Chứng minh rằng đường thẳng $BC$ luôn luôn tiếp xúc với một đường tròn cố định.*

**Lời giải.** Từ giả thiết ta có 4 trường hợp xảy ra:

(1) $M \in Ax, N \in Ay$; (2) $M \in Ax', N \in Ay'$; (3) $M \in Ax', N \in Ay$; (4) $M \in Ax, N \in Ay'$.

Trong 2 trường hợp (1) và (2) do $\angle BAC = \alpha$ không đổi và $M, N$ cố định nên đỉnh $A$ chạy trên cung chứa góc $\alpha$ vẽ trên đoạn $MN$.

Trong 2 trường hợp (3) và (4) đỉnh $A$ chạy trên cung chứa góc $180^\circ - \alpha$ vẽ trên đoạn $MN$ và khác phía với cung chứa góc nói trên.

Vậy $A$ chạy trên đường tròn $(O)$ cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/t5-273-hinh-1.svg' | relative_url }}" alt="Hình vẽ Bài T5/273 trường hợp 1">
</figure>

Ta chỉ cần xét 1 trường hợp đầu, các trường hợp còn lại lập luận tương tự. Từ $A$ kẻ đường thẳng song song với $BC$ cắt đường tròn $(O)$ tại $I$. Kẻ đường cao $AH$ của $\triangle ABC$. Từ $I$ kẻ $IK \perp BC$. Vì $\angle IAN$ bằng hoặc bù với $\angle ACB$ không đổi và $N$ cố định nên $I$ cố định và $IK = AH = h$ không đổi. Vậy $BC$ tiếp xúc với đường tròn cố định tâm $I$ bán kính $h$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/t5-273-hinh-2.svg' | relative_url }}" alt="Hình vẽ nhận xét 2 Bài T5/273">
</figure>

**Nhận xét.** 1. Ít bạn giải được bài này. 2. Điều kiện $BC < MN$ và $\angle BAC < 90^\circ$ là không cần thiết (xem hình vẽ). 3. Các bạn có lời giải tốt: Nguyễn Thị Ngọc Thu (Bắc Ninh); Đặng Quang Khải, Tô Thùy Linh (Hà Nội); Phạm Thế Nghĩa (Bình Thuận); Phạm Văn Thắng (Đồng Nai). — *VŨ KIM THỦY*

## Bài T6/273

*Chứng minh rằng với mỗi số tự nhiên $n > 0$ đều tồn tại số tự nhiên $k$ sao cho số $k \cdot 5^n = \overline{a_m a_{m-1} \dots a_1}$ viết trong hệ thập phân thỏa mãn điều kiện: $a_i$ và $i$ có cùng tính chất chẵn lẻ với mọi $i = 1, 2, \dots, m$.*

**Lời giải.** *(của bạn Vũ Ngọc Minh, 10A1, ĐHSP Hà Nội).*

Xét tập hợp của các số có $n$ chữ số $\overline{a_n \dots a_1}$ trong đó $a_i \equiv i \pmod{2}$ ($i = 1, 2, \dots, n$) ($a_n$ có thể bằng $0$).

Vì rằng với mỗi $i$ chẵn thì $a_i \in \{0, 2, 4, 6, 8\}$ và với mỗi $i$ lẻ thì $a_i \in \{1, 3, 5, 7, 9\}$ nên tập hợp này có $5^n$ số. Ta chứng minh rằng $5^n$ số như vậy tạo thành hệ thặng dư đầy đủ $(\bmod 5^n)$ $(*)$.

Thật vậy giả sử $\overline{a_n \dots a_1} \equiv \overline{b_n \dots b_1} \pmod{5^n}$ hay

$$10^{n-1}a_n + 10^{n-2}a_{n-1} + \dots + 10a_2 + a_1 \equiv 10^{n-1}b_n + \dots + 10b_2 + b_1 \pmod{5^n}$$

$$\Leftrightarrow \sum_{i=1}^n 10^{i-1}(a_i - b_i) \equiv 0 \pmod{5^n}.$$

$\Rightarrow a_1 - b_1 \equiv 0 \pmod 5$ mà $a_1 - b_1 \equiv 0 \pmod 2$ nên $a_1 \equiv b_1 \pmod{10} \Rightarrow a_1 = b_1$.

Giả sử $a_1 = b_1, \dots, a_k = b_k$ ($k \le n - 1$). Ta chứng minh $a_{k+1} = b_{k+1}$. Thật vậy ta có:

$$10^{n-1}(a_n - b_n) + \dots + 10^k(a_{k+1} - b_{k+1}) \equiv 0 \pmod{5^n}$$

$$\Rightarrow 10^k(a_{k+1} - b_{k+1}) \equiv 0 \pmod{5^{k+1}} \Rightarrow a_{k+1} - b_{k+1} \equiv 0 \pmod 5$$

mà $a_{k+1} - b_{k+1} \equiv 0 \pmod 2$ nên $a_{k+1} \equiv b_{k+1} \pmod{10} \Rightarrow a_{k+1} = b_{k+1}$. Khẳng định $(*)$ được chứng minh.

Thành thử tồn tại một số dạng $\overline{a_n \dots a_1}$ với $a_i \equiv i \pmod 2$ ($a_n$ có thể bằng $0$) sao cho $\overline{a_n \dots a_1} \;\vdots\; 5^n$ hay $\overline{a_n \dots a_1} = k \cdot 5^n$ (nếu $n$ chẵn và $a_n = 0$ thì ta thay bằng số $\overline{a_{n-1} \dots a_1}$).

**Nhận xét.** Tòa soạn tuyên dương 14 bạn có lời giải tốt (Hải Dương, Hà Nội, Nghệ An, Thừa Thiên – Huế, Bình Thuận, Quảng Ninh, Tp Hồ Chí Minh, Đà Nẵng, Bắc Ninh, Vĩnh Phúc). Nhiều bạn giải bài toán trên bằng phương pháp quy nạp theo $n$. — *ĐẶNG HÙNG THẮNG*

## Bài T7/273

*Xác định hàm số $f(x)$ liên tục $\mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn:*
1) $f(2x) = 2f(x) \;\forall x \in \mathbb{R}^+$
2) $f[f^2(x)] = xf(x) \;\forall x \in \mathbb{R}^+$
3) $f(x) \in \mathbb{N}^* \;\forall x \in \mathbb{N}^*$.

**Lời giải.** *(của đa số các bạn).*

Ta chứng minh $f(x)$ là hàm đồng biến trên $\mathbb{R}^+$.

Từ $f(x_1) = f(x_2) > 0$, suy ra $f[f^2(x_1)] = f[f^2(x_2)] \Rightarrow x_1f(x_1) = x_2f(x_2)$. Do vậy $x_1 = x_2$. Suy ra $f(x)$ là đơn ánh và liên tục nên nó là hàm đơn điệu thực sự. Mặt khác, theo giả thiết thì $f(2) = 2f(1) > f(1)$ nên $f(x)$ là hàm đồng biến trên $\mathbb{R}^+$.

Với $x = 1$ thì $f[f^2(1)] = f(1)$ nên $f^2(1) = 1$ và $f(1) = 1$. Từ đó theo quy nạp ta có:

$$2^n = f(2^n) < f(2^n + 1) < \dots < f(2^{n+1}) = 2^{n+1},\; \forall n \in \mathbb{N}^*.$$

Do $f(n) \in \mathbb{N}^* \;\forall n \in \mathbb{N}^*$, suy ra $f(n) = n \;\forall n \in \mathbb{N}^*$. Với mọi $m, n \in \mathbb{N}^*$, bằng quy nạp ta có:

$$m = f(m) = 2^n f\left(\frac{m}{2^n}\right).$$

Suy ra $f\left(\dfrac{m}{2^n}\right) = \dfrac{m}{2^n}$ với mọi $m, n$ nguyên dương. Vì rằng với mỗi $x > 0$ tùy ý cho trước đều tồn tại dãy số $\{q_k\}$, $q_k$ có dạng $\dfrac{m}{2^n}$ hội tụ đến $x$ và do $f(x)$ liên tục, nên:

$$x = \lim_{k \to \infty} q_k = \lim_{k \to \infty} f(q_k) = f\left(\lim_{k \to \infty} q_k\right) = f(x).$$

Thử lại, ta thấy hàm số $f(x) = x$ thỏa mãn mọi điều kiện của bài ra.

**Nhận xét.** Đa số các bạn đều xác định đúng đáp số, nhưng chứng minh không chặt chẽ. Tòa soạn nêu tên 26 bạn có lời giải tốt trên cả nước. — *NGUYỄN VĂN MẬU*

## Bài T8/273

*Giải phương trình $3\operatorname{arctg} x - \operatorname{arctg} 3x = \dfrac{\pi}{2}$.*

**Lời giải.** Phương trình đã cho tương đương với phương trình:

$$\operatorname{arctg} 3x = 3\operatorname{arctg} x - \frac{\pi}{2} \qquad (1)$$

Đặt $t = \operatorname{arctg} x$. Phương trình tương đương với:

$$\begin{cases} -\dfrac{\pi}{2} < 3t - \dfrac{\pi}{2} < \dfrac{\pi}{2} \\ 3x = \operatorname{tg}\left(3t - \dfrac{\pi}{2}\right) \end{cases} \qquad (2)$$

Chú ý:

$$\operatorname{tg}\left(3t - \frac{\pi}{2}\right) = -\operatorname{cotg} 3t = -\frac{\cos 3t}{\sin 3t} = \frac{3\cos t - 4\cos^3 t}{3\sin t - 4\sin^3 t} = \frac{3\cos t \sin^2 t - \cos^3 t}{3\sin t \cos^2 t - \sin^3 t} = \frac{3\operatorname{tg}^2 t - 1}{3\operatorname{tg} t - \operatorname{tg}^3 t} = \frac{3x^2 - 1}{3x - x^3}$$

và $-\dfrac{\pi}{2} < 3t - \dfrac{\pi}{2} < \dfrac{\pi}{2} \Leftrightarrow 0 < t < \dfrac{\pi}{3} \Leftrightarrow 0 < x < \sqrt{3}$.

Do đó (2) tương đương với:

$$\begin{cases} 0 < x < \sqrt{3} \\ 3x = \dfrac{3x^2 - 1}{3x - x^3} \end{cases} \Leftrightarrow \begin{cases} 0 < x < \sqrt{3} \\ 3x^4 - 6x^2 - 1 = 0 \end{cases} \Leftrightarrow x = \sqrt{\frac{3 + 2\sqrt{3}}{3}} = \frac{\sqrt{9 + 6\sqrt{3}}}{3}.$$

**Nhận xét.** 1. Tòa soạn nhận được lời giải của 165 bạn. Nhưng do không chú ý điều kiện $0 < x < \sqrt{3}$ nên khoảng một nửa các bạn tính cả nghiệm $x = -\dfrac{\sqrt{9 + 6\sqrt{3}}}{3}$. 2. Tòa soạn biểu dương 12 bạn có lời giải tốt từ Yên Bái, Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Trị, Đà Nẵng, Tp Hồ Chí Minh, Quảng Nam, Lâm Đồng, Tiền Giang. — *NGUYỄN MINH ĐỨC*

## Bài T9/273

*Cho đường tròn $(O, R)$ và một điểm $P$ nằm trong đường tròn. Hai cạnh $Px$ và $Py$ của góc vuông $xPy$ cắt đường tròn ở $A$ và $B$, các tiếp tuyến của đường tròn tại $A$ và $B$ cắt nhau ở điểm $M$. Tìm quỹ tích của điểm $M$ khi góc vuông $xPy$ quay quanh $P$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/t9-273-nghich-dao.svg' | relative_url }}" alt="Hình vẽ giải Bài T9/273 bằng phép nghịch đảo">
</figure>

**Lời giải.** Gọi $N$ là giao điểm của $OM$ và $AB$, thế thì $N$ là trung điểm của $AB$ và $OM$ vuông góc với $AB$ ở $N$. Trong tam giác $AOM$ vuông ở $A$, ta có hệ thức:

$$\overline{OM} \cdot \overline{ON} = \overline{OA}^2 = R^2 \text{ (không đổi)} \qquad (1)$$

Từ (1) suy ra: $M$ là ảnh của $N$ trong phép nghịch đảo cực $O$ đối với đường tròn $(O, R)$ đã cho với phương tích nghịch đảo $p = R^2$. Bởi vậy, trước hết ta tìm quỹ tích trung điểm $N$ của $AB$.

Trong $\triangle APB$ vuông ta có $PN = AN = BN = \dfrac{1}{2}AB$.

Gọi $I$ là trung điểm của $OP$, theo công thức đường trung tuyến:

$$ON^2 + PN^2 = 2IN^2 + \frac{1}{2}OP^2; \qquad (2)$$

Mặt khác, vì $PN = AN$ và $ON \perp AN$ nên ta được:

$$ON^2 + PN^2 = ON^2 + AN^2 = OA^2 = R^2 \qquad (3)$$

Từ (2) và (3) suy ra: $4IN^2 + OP^2 = 2R^2$. Từ đó, ta được:

$$IN = \rho = \frac{1}{2}\sqrt{2R^2 - d^2}, \quad \text{trong đó } d = OP < R; \qquad (4)$$

Vậy $N$ nằm trên đường tròn tâm $I$, bán kính $\rho = \dfrac{1}{2}\sqrt{2R^2 - d^2}$.

Đảo lại, lấy một điểm $N$ bất kì trên đường tròn $(I, \rho)$, thế thì $IN = \rho = \dfrac{1}{2}\sqrt{2R^2 - d^2}$ và do đó $4IN^2 = 2R^2 - OP^2$, hay là:

$$R^2 = 2IN^2 + \frac{1}{2}OP^2 = ON^2 + PN^2.$$

Từ đó $ON < R$, nghĩa là $N$ nằm bên trong đường tròn $(O, R)$. Bây giờ qua $N$ dựng dây cung $AB$ của đường tròn đã cho $(O, R)$ vuông góc với $ON$ ở điểm $N$. Thế thì $N$ là trung điểm của $AB$ và ta được:

$$PA^2 + PB^2 = 2PN^2 + \frac{1}{2}AB^2 = 2(R^2 - ON^2) + \frac{1}{2}AB^2 = 2(OA^2 - ON^2) + \frac{1}{2}AB^2 = 2AN^2 + \frac{1}{2}AB^2 = \frac{1}{2}AB^2 + \frac{1}{2}AB^2 = AB^2.$$

Suy ra $PA \perp PB$.

Đến đây ta kết luận: Quỹ tích các trung điểm $N$ của dây cung $AB$ là đường tròn tâm $I$ (trung điểm của $OP$), bán kính $\rho = \dfrac{1}{2}\sqrt{2R^2 - d^2}$.

Cuối cùng, từ (1) dẫn đến kết luận: Quỹ tích các điểm $M$ là một đường tròn, là ảnh của đường tròn tâm $I$ bán kính $\rho$ xác định như trên.

Có thể chỉ ra cách dựng cụ thể đường tròn quỹ tích của $M$ như sau: Gọi $C$ và $D$ là các giao điểm của đường thẳng $OP$ với đường tròn $(I, \rho)$ rồi dựng các điểm $E$ và $F$ thỏa mãn các hệ thức:

$$\overline{OC} \cdot \overline{OE} = \overline{OD} \cdot \overline{OF} = R^2.$$

Thế thì đường tròn đường kính $EF$ (tâm là trung điểm $J$ của $EF$) là quỹ tích của $M$ cần tìm. Thật vậy, phép nghịch đảo cực $O$, phương tích $p = R^2$ đối với đường tròn $(O, R)$ biến $C$ thành $E$, $D$ thành $F$, $N$ thành $M$, và do đó biến đường tròn $(I, \rho)$ đường kính $CD$ thành đường tròn đường kính $EF$.

*Nhận xét:* vì $OI = \dfrac{d}{2} < R - \rho = R - \dfrac{1}{2}\sqrt{2R^2 - d^2}$ nên đường tròn $(I, \rho)$ nằm bên trong đường tròn $(O, R)$ đã cho, và do đó (theo (1)), đường tròn $(O, R)$ nằm bên trong đường tròn quỹ tích của $M$.

**Nhận xét.** Đa số các bạn biết dùng phép nghịch đảo, song nhiều bạn chưa chứng minh chặt chẽ phần đảo và chưa nhận xét vị trí tương đối. Các bạn có lời giải tương đối tốt: Nguyễn Tuấn Thiện (Hà Nội); Nguyễn Trung Lập (Vĩnh Phúc); Bùi Thanh Hà (Phú Thọ); Lê Bá Dũng (Nghệ An); Lương Thế Nhân (Tp Hồ Chí Minh). — *NGUYỄN ĐĂNG PHÁT*

## Bài T10/273

*Cho hình trụ $T_1$. Ta gọi hình trụ $T_2$ là nội tiếp ngang $T_1$ nếu mỗi đáy của $T_1$ chứa đúng một đường sinh của $T_2$ và mặt xung quanh của $T_1$ chứa bốn điểm của đường tròn đáy của $T_2$. Hình trụ $T_1$ phải thỏa mãn điều kiện gì để có vô hạn hình trụ $T_1, T_2, \dots, T_n, \dots$ mà mỗi hình trụ đứng sau nội tiếp ngang hình trụ đứng trước.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/t10-273-hinh-tru.svg' | relative_url }}" alt="Hình 1: Hình trụ nội tiếp ngang trong Bài T10/273">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $d_n, h_n$ tương ứng là đường kính đáy và đường sinh của hình trụ $T_n$. Dễ thấy:

$$d_{n+1} = h_n,\quad h_{n+1}^2 = d_n^2 - d_{n+1}^2 \quad (\text{h. 1}).$$

Suy ra: $h_{n+1}^2 = d_n^2 - h_n^2$. Vậy với mỗi $n$ tồn tại hình trụ $T_{n+1}$ nội tiếp ngang hình trụ $T_n \Leftrightarrow d_n^2 - h_n^2 > 0 \Leftrightarrow \dfrac{d_n^2}{h_n^2} > 1 \quad (1)$.

Xét dãy $(a_n)$ trong đó $a_n = \dfrac{d_n^2}{h_n^2}$. Ta thấy:

$$\frac{1}{a_{n+1}} = \frac{h_{n+1}^2}{d_{n+1}^2} = \frac{d_n^2 - h_n^2}{h_n^2} = a_n - 1 \Rightarrow a_n = 1 + \frac{1}{a_{n+1}} \quad \text{với mọi } n.$$

Vì hàm số $f(x) = 1 + \dfrac{1}{x}$ trên $(0, +\infty)$ là hàm giảm nên:

$$a_n > 1 \Leftrightarrow f(a_n) < f(1) \Leftrightarrow a_{n-1} < f(1) \Leftrightarrow f(a_{n-1}) > f(f(1)) \Leftrightarrow a_{n-2} > f(f(1)) \dots \qquad (*)$$

Đặt $b_1 = 1, b_2 = f(1), b_3 = f(f(1)), \dots$. Từ $(*)$ suy ra: nếu $n$ lẻ thì $a_n > 1 \Leftrightarrow a_1 > b_n$; nếu $n$ chẵn thì $a_n > 1 \Leftrightarrow a_1 < b_n$.

Vậy: $a_n > 1\;(\forall n) \Leftrightarrow b_{2n+1} < a_1 < b_{2m}\;(\forall m, n \in \mathbb{N})$.

Xét hàm số $g(x) = f(f(x)) = 2 - \dfrac{1}{x + 1}$ trên $(0, +\infty)$. Dễ thấy $g(x)$ là hàm tăng. Vì $b_1 = 1 < \dfrac{3}{2} = b_3 \Rightarrow b_5 = g(b_3) > g(b_1) = b_3 \dots$ nên $b_1, b_3, b_5, \dots$ là dãy tăng. Tương tự như vậy $b_2, b_4, b_6, \dots$ là dãy giảm.

Ta thấy khi $n$ tăng vô hạn thì dãy $(b_n)$ hội tụ về $b = \dfrac{1 + \sqrt{5}}{2}$. Thật vậy, vì $b = f(b)$ và $b_n > 1\;(\forall n)$ nên ta có:

$$|b - b_n| = |f(b) - f(b_{n-1})| = \left|\frac{1}{b} - \frac{1}{b_{n-1}}\right| = \frac{|b - b_{n-1}|}{b b_{n-1}} < \frac{|b - b_{n-1}|}{b} < \dots < \frac{|b - b_1|}{b^{n-1}}$$

mà dãy số này dần tới $0$ khi $n \to \infty$.

Vậy $b_{2n+1} < a_1 < b_{2m}\;(\forall m, n \in \mathbb{N}) \Leftrightarrow a_1 = \dfrac{1 + \sqrt{5}}{2} \quad (3)$.

Từ (1), (2), (3) ta có kết luận: $T_1$ thỏa mãn điều kiện đề bài $\Leftrightarrow \dfrac{d_1}{h_1} = \sqrt{\dfrac{1 + \sqrt{5}}{2}}$.

**Nhận xét.** 1) Bài này có 42 bạn tham gia giải, 6 bạn giải sai. 2) Các bạn có lời giải tương đối tốt: Ngô Xuân Bách (Hải Dương); Nguyễn Hoài Anh, Nguyễn Tuấn Thiện, Nguyễn Tuấn Dương (Hà Nội); Nguyễn Thừa Thắng (Hà Tĩnh). — *NGUYỄN MINH HÀ*

## Bài L1/273

*Cho mạch điện như hình vẽ: $E = 60\text{V}$; $r = 1\Omega$; $R_1 = 2\Omega$; $R_2 = 6\Omega$. Có 8 bóng đèn: $Đ_1$: $10\text{V}–10\text{W}$; $Đ_2$: $10\text{V}–10\text{W}$; $Đ_3$: $10\text{V}–11\text{W}$; $Đ_4$: $10\text{V}–12\text{W}$; $Đ_5$: $8\text{V}–5\text{W}$; $Đ_6$: $8\text{V}–10\text{W}$; $Đ_7$: $7\text{V}–7\text{W}$; $Đ_8$: $7\text{V}–8\text{W}$. Hãy mắc các bóng đèn trên đây cùng với các điện trở phụ thành một bộ điện trở và mắc bộ điện trở đó vào hai điểm $A, B$ của mạch sao cho thỏa mãn hai điều kiện sau: 1) Các đèn sáng bình thường; 2) Tiết kiệm nhất. Tính giá trị các điện trở phụ đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/l1-273-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/273">
</figure>

**Hướng dẫn giải.** Tổng công suất các đèn khi chúng sáng bình thường là $P_{\text{đ}} = 73\text{W} = \text{const}$. Công suất và hiệu suất của mạch là:

$$P = EI;\quad H = \frac{P_{\text{đ}}}{P} = \frac{P_{\text{đ}}}{EI}.$$

Như vậy $H_{\max} \Leftrightarrow I_{\min}$, với $I$ là cường độ dòng điện mạch chính, $I = I_{R_2} + I_b$ ($I_b$ là cường độ dòng điện qua bộ điện trở). Muốn cho $I_b$ nhỏ nhất ta mắc các bóng đèn và điện trở phụ như sau:

$$(Đ_1 \parallel Đ_4) \text{ nt } (Đ_2 \parallel Đ_3 \parallel R_3) \text{ nt } (Đ_5 \parallel Đ_6 \parallel R_4) \text{ nt } (Đ_7 \parallel Đ_8 \parallel R_5) \text{ nt } R_6.$$

Như vậy $I_b = I_{\text{đ}_1} + I_{\text{đ}_4} = 2{,}2\text{A} \Rightarrow U_{AB} = 2{,}2 R_b$, với $R_b$ là điện trở tương đương của bộ điện trở:

$$E = U_{AB} + I(r + R_1) = 2{,}2 R_b + \left(\frac{2{,}2 R_b}{6} + 2{,}2\right)3 = 60$$

$$\Rightarrow R_b = \frac{178}{11}\,\Omega \Rightarrow U_{AB} = 35{,}6\text{V} \Rightarrow U_{R_6} = 0{,}6\text{V}$$

$$\Rightarrow R_6 = \frac{0{,}6}{2{,}2} = \frac{3}{11}\,\Omega;\quad R_3 = \frac{U_2}{I_b - I_{\text{đ}_2} - I_{\text{đ}_3}} = 100\,\Omega;$$

$$R_4 = \frac{U_5}{I_b - I_{\text{đ}_5} - I_{\text{đ}_6}} = \frac{32}{13}\,\Omega;\quad R_5 = \frac{U_7}{I_b - I_{\text{đ}_7} - I_{\text{đ}_8}} = 122{,}5\,\Omega;$$

$$H = \frac{P_{\text{đ}}}{EI} = \frac{73}{60\left(\dfrac{35{,}6}{6} + 2{,}2\right)} \approx 15\%.$$

**Nhận xét.** Các em có lời giải gọn và đúng: Hoàng Trọng Huy (Yên Bái); Bùi Quang Sơn (Nghệ An); Trương Hữu Cát (Hà Tĩnh); Trần Tấn Lộc (Tiền Giang). — *MAI ANH*

## Bài L2/273

*Hình vẽ bên biểu thị sự quan sát vật $AB$ qua kính hiển vi với vật kính $MN$ và thị kính $PQ$. Màn chắn $D$ có lỗ tròn $mn$ là nơi đặt mắt. Cho biết: Mắt bình thường, điểm cực cận cách mắt $d = 20\text{cm}$. Vật $AB$ cách vật kính $d_1 = 1{,}8\text{cm}$. Khoảng cách 2 thấu kính $l = 18\text{cm}$. Khi đặt mắt cách thị kính $a = 2\text{cm}$ thì thấy ảnh rõ nét mà không cần điều tiết, đồng thời lỗ tròn $mn = 2\text{mm}$ sẽ hứng gọn toàn bộ ánh sáng từ vật qua kính hiển vi tới mắt.*

*1) Tính các tiêu cự của vật kính và thị kính, đường kính tiết diện kính hiển vi, độ bội giác khi ảnh ở vô cực.*

*2) Bỏ kính hiển vi thì mắt có nhìn rõ vật $AB$ không, tại sao?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/277/figures/l2-273-kinh-hien-vi.svg' | relative_url }}" alt="Sơ đồ kính hiển vi Bài L2/273">
</figure>

**Hướng dẫn giải.** 1) Với thị kính $PQ$ thì vật thật là vật kính $MN$ có ảnh thật $mn$, từ đó:

$$f_2 = \frac{al}{l + a} = \frac{18 \cdot 2}{18 + 2} = 1{,}8\text{ (cm)} \quad \text{và} \quad \frac{MN}{mn} = \frac{l}{a} \Rightarrow MN = 9mn = 1{,}8\text{ (cm)}.$$

Mắt quan sát ở trạng thái không cần điều tiết nên ảnh $A_2B_2$ của $AB$ ở vô cực, ảnh trung gian nằm tại tiêu diện của thị kính $PQ$:

$$d_2 = f_2 = 1{,}8\text{ (cm)};\quad d'_1 = l - f_2 = 18 - f_2 = 16{,}2\text{ (cm)} \Rightarrow f_1 = 1{,}62\text{ (cm)}.$$

Ta có:

$$G_\infty = \frac{\alpha'}{\alpha_0} = \frac{A_1B_1 / f_2}{AB / d} = \frac{d'_1}{d_1} \times \frac{d}{f_2} = \frac{16{,}2}{1{,}8} \times \frac{20}{1{,}8} = 100.$$

2) Vì $k = 9 \times \dfrac{1}{9} = 1 \Rightarrow AB = mn = 2\text{ (mm)}$.

Vật $AB$ cách mắt $h = d_1 + l + a = 21{,}8\text{ (cm)}$. Góc trông vật $\alpha = \dfrac{AB}{d} = \dfrac{2}{218} \approx 0{,}009\text{ rad} > \varepsilon$. Vì $h > d$ nên bỏ kính hiển vi đi mắt vẫn nhìn rõ nét vật $AB$.

**Nhận xét.** Chỉ có em *Trần Trọng*, lớp 11B, THPT Bỉm Sơn, Thanh Hóa là có lời giải gần hoàn chỉnh. — *MAI ANH*
