---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/259 – T8/259, L1/259 – L2/259 và T1–T2/THCS kỷ niệm 35 năm)"
slug: "04-giai-bai-ky-truoc-259"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 263
month: "05"
year: 1999
magazine_pages: "4–11"
pages: "4–11"
lang: vi
permalink: /thtt/263/04-giai-bai-ky-truoc-259/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/259

**Đề bài.** Cho dãy số $p_1, p_2, p_3, \dots$ được xác định như sau: $p_1 = 5$ và $p_n$ là thừa số nguyên tố lớn nhất của số $1 + p_1 p_2 \dots p_{n-1}$ với mọi $n \ge 2$. Chứng minh rằng $p_n \ne 7$ với mọi $n$.

**Lời giải.**
Ta có $p_1 = 5$, $p_1 + 1 = 6 \implies p_2 = 3$; $p_1 p_2 + 1 = 16 \implies p_3 = 2$.

Khi đó với $k \ge 4$ thì $N_k = 1 + 5 \cdot 3 \cdot 2 \dots p_{k-1}$ không chia hết cho $2, 3, 5$, suy ra $p_k \notin \{2, 3, 5\}$ với mọi $k \ge 4$.

Giả sử tồn tại $k \ge 4$ sao cho $p_k = 7$. Khi đó $N_k = 7^r \implies p_1 p_2 \dots p_{k-1} = 7^r - 1$. Vì $p_1 = 5$ nên $7^r \equiv 1 \pmod{5} \implies r = 4t$.

Lại có $7 \equiv -1 \pmod{4} \implies 7^r \equiv (-1)^{4t} \equiv 1 \pmod{4} \implies p_1 p_2 p_3 \dots p_{k-1} \;\vdots\; 4 \implies p_1 p_2 p_4 \dots p_{k-1} \;\vdots\; 2$. Điều này vô lí vì $p_i \ne 2$ với mọi $i \ne 3$.

**Nhận xét.** Nhiều bạn tham gia giải đúng bài này; tiêu biểu có Trương Bảo Nam (Bắc Ninh), Vũ Hoàng Hiệp (Hải Phòng), Hồ Thị Thanh Trang (Đắc Lắc), Phạm Văn Hùng (Vĩnh Phúc), Nguyễn Văn Huấn (Đồng Tháp), Nguyễn Quang Linh (Hà Tĩnh), Nguyễn Đức Lương (Hải Dương), Hoàng Kim (Quảng Bình), Vũ Văn Hoan (Nam Định), Đào Quý Thịnh (Phú Thọ), Chu Tiến Dũng (Sơn La), Trần Trung Huy (Khánh Hòa)... *(Đặng Hùng Thắng)*

## Bài T2/259

**Đề bài.** Chứng minh rằng nếu $m, n$ là hai số thỏa mãn
$$19|m| + 5|n| \ge 2000 \tag{1}$$
thì phương trình sau có nghiệm:
$$20m x^2 + 5n x + 100 - m = 0. \tag{2}$$

**Lời giải** *(của Nguyễn Hồng Điệp, 7A, THCS Vĩnh Tường, Vĩnh Phúc).*

- Với $m = 0$, phương trình (2) trở thành $5nx + 100 = 0$. Từ (1) suy ra $n \ne 0$, nên (2) có nghiệm $x = -\dfrac{20}{n}$.
- Với $m \ne 0$, phương trình (2) có nghiệm khi $\Delta \ge 0$. Xét:
  $$\begin{aligned} \Delta &= (5n)^2 - 4(100 - m)\cdot 20m = 25n^2 - 8000m + 80m^2 \\ &\ge 25n^2 - 4(19|m| + 5|n|)|m| + 80m^2 \quad \text{(do điều kiện (1))} \\ &= 25n^2 + 4m^2 - 20|m|\cdot |n| = (5|n| - 2|m|)^2 \ge 0. \end{aligned}$$

Vậy với mọi $m, n$ thỏa mãn (1), phương trình (2) luôn có nghiệm.

**Nhận xét.** Nhiều bạn trên cả nước có lời giải tốt, tiêu biểu như Vũ Vinh Quang (Bắc Ninh), Nguyễn Đình Hòa (Phú Thọ), Nguyễn Mạnh Tuấn, Phạm Minh Tuấn (Hà Nội), Vũ Trường Giang, Phạm Đức Hiệp (Hải Phòng), Ngô Xuân Bách (Hải Dương), Vũ Văn Hoan (Nam Định), Đặng Duy Hưng (Ninh Bình), Lương Ngọc Giáp (Thanh Hóa), Mai Thanh Hoàng (Nghệ An), Nguyễn Hoa Cương (Khánh Hòa), Nguyễn Hoàng Hiển, Đỗ Tiến Sĩ (TP. Hồ Chí Minh), Võ Huy Phương (An Giang), Châu Hoàng Huy (Đồng Tháp)... *(Tố Nguyên)*

## Bài T3/259

**Đề bài.** Giải phương trình
$$(x + 3\sqrt{x} + 2)(x + 9\sqrt{x} + 18) = 168x.$$

**Lời giải.** Điều kiện $x \ge 0$. Biến đổi tương đương phương trình đã cho:
$$\begin{aligned} &(\sqrt{x} + 1)(\sqrt{x} + 2)(\sqrt{x} + 3)(\sqrt{x} + 6) = 168x \\ \iff\;& (x + 5\sqrt{x} + 6)(x + 7\sqrt{x} + 6) = 168x \\ \iff\;& (x + 6\sqrt{x} + 6)^2 = 169x \\ \iff\;& x + 6\sqrt{x} + 6 = 13\sqrt{x} \quad (\text{do } \sqrt{x} \ge 0,\; x \ge 0) \\ \iff\;& x - 7\sqrt{x} + 6 = 0 \\ \iff\;& (\sqrt{x} - 1)(\sqrt{x} - 6) = 0. \end{aligned}$$
Từ đó $x = 1$ hoặc $x = 36$.

**Nhận xét.** Một số bạn giải sai do không loại hai giá trị âm của $\sqrt{x}$. Có thể đưa phương trình về dạng $(\sqrt{x} - 1)(\sqrt{x} - 6)(x + 19\sqrt{x} + 6) = 0$ để kết luận trực tiếp. Nhiều bạn giải tốt, tiêu biểu như Chu Tiến Dũng (Sơn La), Đỗ Trung Kiên (Yên Bái), Dương Việt Cường (Thái Nguyên), Phạm Đức Hiệp, Vũ Ngọc Minh (Hải Phòng), Lê Anh Ngọc (Hải Dương), Hoàng Xuân Quang (Vĩnh Phúc), Nguyễn Hoàng Thạch, Lê Thái Hưng (Hà Nội), Trịnh Anh Quang (Nam Định), Lưu Đức Chiến (Thanh Hóa), Mai Thanh Hoàng (Nghệ An), Lê Trần Phước Cường (Đà Nẵng), Nguyễn Hoa Cương (Khánh Hòa), Nguyễn Đình Khuông (TP. Hồ Chí Minh), Ngô Trí Đạt (lớp 5, Nghệ An)... *(Vũ Kim Thủy)*

## Bài T4/259

**Đề bài.** Cho các đường tròn tâm $O_1$ bán kính $R_1$ và tâm $O_2$ bán kính $R_2$ sao cho tiếp tuyến chung ngoài $M_1 M_2$ vuông góc với tiếp tuyến chung trong $N_1 N_2$ tại điểm $A$. Gọi tiếp tuyến chung trong thứ hai là $P_1 P_2$ (các tiếp điểm $M_1, N_1, P_1$ thuộc đường tròn $(O_1)$ và $M_2, N_2, P_2$ thuộc đường tròn $(O_2)$). Tính diện tích tam giác $AP_1 P_2$ theo $R_1$ và $R_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-04-t4-259.svg' | relative_url }}" alt="Hình vẽ bài T4/259">
  <figcaption>Hình vẽ minh họa bài T4/259</figcaption>
</figure>

**Lời giải.**
Do đối xứng qua trục $O_1 O_2$ nên $N_1 N_2, P_1 P_2$ và $O_1 O_2$ đồng quy tại $K$ và $N_1 N_2 = P_1 P_2$. Vì $N_1 N_2 \perp M_1 M_2$ nên $AN_1 = R_1$ và $AN_2 = R_2$. Giả sử $R_1 > R_2$, ta có:
$$N_1 N_2 = P_1 P_2 = R_1 - R_2. \tag{1}$$

Mặt khác, do $O_1 N_1 \parallel O_2 N_2$ nên:
$$\frac{N_2 K}{N_1 K} = \frac{R_2}{R_1} \implies \frac{N_2 K}{N_1 N_2} = \frac{R_2}{R_1 + R_2}.$$
Kết hợp với (1) suy ra:
$$P_2 K = N_2 K = \frac{R_2(R_1 - R_2)}{R_1 + R_2}. \tag{2}$$

Từ đó:
$$AK = AN_2 + N_2 K = R_2 + \frac{R_2(R_1 - R_2)}{R_1 + R_2} = \frac{2R_1 R_2}{R_1 + R_2}. \tag{3}$$

Gọi $E$ là giao điểm của hai tiếp tuyến $P_1 P_2$ và $M_1 M_2$. Ta có:
$$M_1 M_2 = EM_1 + EM_2 = EM_1 + EP_2 = EM_1 + EP_1 + P_1 P_2 = 2EM_1 + P_1 P_2.$$
Mặt khác $M_1 M_2 = R_1 + R_2 = AN_1 + AN_2 = 2AN_2 + N_1 N_2$. Suy ra $EM_1 = AN_2 = R_2$, nên:
$$AE = AM_1 - EM_1 = R_1 - R_2 \tag{4}$$
và $EM_2 = EA + AM_2 = R_1 - R_2 + R_2 = R_1$.

Từ (2) và (4) có:
$$EK = EP_2 - P_2 K = EM_2 - P_2 K = R_1 - \frac{R_2(R_1 - R_2)}{R_1 + R_2} = \frac{R_1^2 + R_2^2}{R_1 + R_2}. \tag{5}$$

Xét $\triangle AEK$ vuông tại $A$ với đường cao $AH$, ta có $AH \cdot EK = AE \cdot AK$. Từ (3), (4), (5) suy ra:
$$AH = \frac{AE \cdot AK}{EK} = \frac{2R_1 R_2 (R_1 - R_2)}{R_1^2 + R_2^2}.$$
Vậy:
$$S_{AP_1 P_2} = \frac{1}{2} AH \cdot P_1 P_2 = \frac{R_1 R_2 (R_1 - R_2)^2}{R_1^2 + R_2^2}.$$

**Nhận xét.** Rất nhiều bạn giải được bài này, một số còn dùng công thức lượng giác vượt chương trình THCS. Các bạn có lời giải ngắn gọn tiêu biểu: Nguyễn Hùng Cường (Phú Thọ), Trần Hương Xuân (Vĩnh Phúc), Nguyễn Hoàng Thạch (Hà Nội), Ngô Xuân Bách (Hải Dương), Bùi Văn Tuấn, Phạm Đức Hiệp (Hải Phòng), Trần Anh Tuấn, Vũ Văn Hoan (Nam Định), Nguyễn Việt Hải (Ninh Bình), Hà Xuân Giáp (Thanh Hóa), Nguyễn Việt Quang (Nghệ An), Hoàng Anh (Quảng Bình), Trần Quang (Đắc Lắc), Nguyễn Hoàng Việt (Khánh Hòa), Nguyễn Văn Huấn (Đồng Tháp)... *(Vũ Đình Hòa)*

## Bài T5/259

**Đề bài.** Cho 4 số dương $a, b, c, d$. Giả sử phương trình $ax^4 - ax^3 + bx^2 - cx + d = 0$ có 4 nghiệm thuộc khoảng $\left(0;\; \dfrac{1}{2}\right)$ (không nhất thiết phân biệt). Chứng minh bất đẳng thức:
$$21a + 164c \ge 80b + 320d.$$

**Lời giải** *(của Trần Tuấn Anh, 11 Toán, PTTH Lê Quý Đôn, Nha Trang, Khánh Hòa).*

Gọi 4 nghiệm của phương trình là $x_1, x_2, x_3, x_4 \in \left(0;\; \dfrac{1}{2}\right)$. Theo định lí Vi-ét:
$$\begin{cases} x_1 + x_2 + x_3 + x_4 = 1, \\ x_1 x_2 + x_1 x_3 + x_1 x_4 + x_2 x_3 + x_2 x_4 + x_3 x_4 = \dfrac{b}{a}, \\ x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4 = \dfrac{c}{a}, \\ x_1 x_2 x_3 x_4 = \dfrac{d}{a}. \end{cases}$$

Vì $a > 0$, bất đẳng thức cần chứng minh tương đương với:
$$21 + 164\frac{c}{a} \ge 80\frac{b}{a} + 320\frac{d}{a}$$
$$\iff 21 + 164(x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4) \ge 80(x_1 x_2 + \dots + x_3 x_4) + 320 x_1 x_2 x_3 x_4. \tag{*}$$

Áp dụng bất đẳng thức Côsi cho các số dương $1 - 2x_1, 1 - 2x_2, 1 - 2x_3$:
$$(1 - 2x_1)(1 - 2x_2)(1 - 2x_3) \le \left(\frac{3 - 2(x_1 + x_2 + x_3)}{3}\right)^3 = \left(\frac{1 + 2x_4}{3}\right)^3$$
$$\implies 27(1 - 2x_1)(1 - 2x_2)(1 - 2x_3) \le (1 + 2x_4)^3. \tag{1}$$

Tương tự:
$$27(1 - 2x_1)(1 - 2x_2)(1 - 2x_4) \le (1 + 2x_3)^3, \tag{2}$$
$$27(1 - 2x_1)(1 - 2x_3)(1 - 2x_4) \le (1 + 2x_2)^3, \tag{3}$$
$$27(1 - 2x_2)(1 - 2x_3)(1 - 2x_4) \le (1 + 2x_1)^3. \tag{4}$$

Nhân từng vế (1), (2), (3), (4) và khai căn bậc ba hai vế, ta được:
$$81(1 - 2x_1)(1 - 2x_2)(1 - 2x_3)(1 - 2x_4) \le (1 + 2x_1)(1 + 2x_2)(1 + 2x_3)(1 + 2x_4).$$
Khai triển và rút gọn (kết hợp $x_1 + x_2 + x_3 + x_4 = 1$) ta thu được đúng bất đẳng thức (*).

Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = x_3 = x_4 = \dfrac{1}{4}$, tức là $\dfrac{b}{a} = \dfrac{3}{8}$, $\dfrac{c}{a} = \dfrac{1}{16}$, $\dfrac{d}{a} = \dfrac{1}{256}$.

**Nhận xét.** Một số bạn mắc sai lầm khi cho rằng $f(0)f\left(\frac{1}{2}\right) < 0$ hoặc viết nhầm hệ thức Vi-ét. Bạn Tô Minh Hoàng và Đào Văn Huy (Hải Dương) có lời giải khác bằng cách xây dựng dãy số đánh giá hàm 4 biến. Các bạn giải tốt: Phạm Quốc Hoàng, Phạm Hồng Quân (Hải Dương), Lê Anh Tuấn, Trần Việt Anh (Quảng Trị), Tạ Hoàng Hải (Bắc Ninh), Trần Hoàng Đức Chính (Thừa Thiên – Huế). *(Lê Thống Nhất)*

## Bài T6/259

**Đề bài.** Cho hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn phương trình $f(4x) + 1999f(2x) = 2000f(x)$ với mọi $x \in \mathbb{R}^+$. Chứng minh rằng tồn tại số thực $k > 1$ để $f(x) = f(kx)$ với mọi $x \in \mathbb{R}^+$.

**Lời giải** *(của Trần Hoàng Đức Chính, 12T ĐHKH Huế; Phạm Ngọc Lợi, Phạm Hồng Quân, Hải Dương; Trần Tuấn Anh, Khánh Hòa).*

Với mỗi $x \in \mathbb{R}^+$, đặt $u_n = f(2^n x)$ ($n = 0, 1, 2, \dots$). Từ điều kiện đã cho suy ra bằng quy nạp:
$$f(2^{n+2} x) + 1999 f(2^{n+1} x) = 2000 f(2^n x),$$
hay:
$$u_{n+2} + 1999 u_{n+1} - 2000 u_n = 0 \quad (n = 0, 1, \dots).$$

Phương trình đặc trưng $X^2 + 1999X - 2000 = 0$ có hai nghiệm $X_1 = 1$ và $X_2 = -2000$. Do đó:
$$u_n = a X_1^n + b X_2^n = a + b(-2000)^n.$$

Vì $f(x) > 0$ nên $u_n > 0$ với mọi $n \ge 0$:
- Nếu $b > 0$ thì với $n$ lẻ đủ lớn ta có $u_n < 0$ (vô lí).
- Nếu $b < 0$ thì với $n$ chẵn đủ lớn ta có $u_n < 0$ (vô lí).

Vậy $b = 0$, suy ra $u_n = u_0$, hay $f(2^n x) = f(x)$ với mọi $n = 1, 2, \dots$ và mọi $x \in \mathbb{R}^+$ (chẳng hạn chọn $k = 2$).

**Nhận xét.** Đây là bài toán cơ bản loại khó, rất ít lời giải đúng do đa số bạn đọc chưa thành thạo phương trình sai phân. *(Nguyễn Văn Mậu)*

## Bài T7/259

**Đề bài.** Cho ba dãy số $(x_n), (y_n), (z_n)$ ($n = 0, 1, 2, \dots$) xác định bởi $x_0, y_0, z_0 > 0$ và
$$x_{n+1} = x_n + \frac{1}{y_n z_n}, \quad y_{n+1} = y_n + \frac{1}{z_n x_n}, \quad z_{n+1} = z_n + \frac{1}{x_n y_n} \quad (\forall n \ge 0).$$
Tìm tất cả các số thực $a$ để $x_n > a\sqrt[3]{n}$ với mọi $n$.

**Lời giải.**
Từ giả thiết suy ra $x_n > 0, y_n > 0, z_n > 0$ và:
$$\frac{x_{n+1}}{x_n} = \frac{y_{n+1}}{y_n} = \frac{z_{n+1}}{z_n} = 1 + \frac{1}{x_n y_n z_n} \quad (\forall n \ge 0).$$
Do đó $\dfrac{x_{n+1}}{y_{n+1}} = \dfrac{x_n}{y_n} = \dots = \dfrac{x_0}{y_0}$ và $\dfrac{x_{n+1}}{z_{n+1}} = \dfrac{x_n}{z_n} = \dots = \dfrac{x_0}{z_0}$.

Bởi vậy:
$$x_{n+1} = x_n + \left(\frac{x_n}{y_n}\right)\left(\frac{x_n}{z_n}\right)\frac{1}{x_n^2} = x_n + \frac{u}{x_n^2} \quad (\forall n \ge 0), \tag{1}$$
trong đó đặt $u = \dfrac{x_0^2}{y_0 z_0}$.

Từ (1) ta có $0 < x_0 < x_1 < x_2 < \dots$ và $\lim_{n \to +\infty} x_n = +\infty$ (vì phương trình $x = x + \dfrac{u}{x^2}$ không có nghiệm hữu hạn $x > 0$). Cũng từ (1):
$$x_{n+1}^3 = x_n^3 + 3u + 3\frac{u^2}{x_n^3} + \frac{u^3}{x_n^6} \tag{2}$$
$$\implies x_{n+1}^3 > x_n^3 + 3u > \dots > x_0^3 + 3(n+1)u > 3(n+1)u,$$
tức là $x_n > \sqrt[3]{3u}\cdot \sqrt[3]{n}$ với mọi $n \ge 0$. Do đó mọi $a \le \sqrt[3]{3u}$ đều thỏa mãn yêu cầu bài toán.

Ta chứng minh nếu $a > \sqrt[3]{3u}$ thì tồn tại $n \in \mathbb{N}$ sao cho:
$$a\sqrt[3]{n} > x_n. \tag{3}$$
Thật vậy, chọn $\varepsilon > 0$ sao cho $a > \sqrt[3]{3u + \varepsilon}$. Từ (2) kết hợp với $\lim_{n \to +\infty} x_n = +\infty$, suy ra tồn tại $m \in \mathbb{N}$ sao cho $x_{n+1}^3 < x_n^3 + 3u + \varepsilon$ với mọi $n \ge m$. Hệ quả là:
$$\frac{x_n^3}{n} \le \frac{x_m^3 + (3u + \varepsilon)(n - m)}{n} \quad (\forall n \ge m).$$
Mặt khác:
$$\lim_{n \to +\infty} \frac{x_m^3 + (3u + \varepsilon)(n - m)}{n} = 3u + \varepsilon < a^3,$$
nên tồn tại $n \in \mathbb{N}$ sao cho $\dfrac{x_n^3}{n} < a^3$, tức có (3).

Vậy tất cả các số thực $a$ cần tìm là:
$$a \le \sqrt[3]{3u} = \sqrt[3]{\frac{3x_0^2}{y_0 z_0}}.$$

**Nhận xét.** Gần 50 bạn gửi lời giải, phần lớn có cùng hướng tư duy nhưng khác nhau ở bước chứng minh khẳng định (3). Các bạn có lời giải chặt chẽ hơn cả: Phạm Ngọc Lợi (Hải Dương), Phan Văn Tiến (Thanh Hóa), Hoàng Minh Sơn (Nghệ An), Trần Việt Anh (Quảng Trị), Huỳnh Công Phước (Thừa Thiên – Huế), Lương Anh Hùng (Bà Rịa – Vũng Tàu). *(Nguyễn Minh Đức)*

## Bài T8/259

**Đề bài.** Cho tam giác $ABC$. Các đường tròn bàng tiếp của tam giác đó tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $A_1, B_1, C_1$. Các đường thẳng $AA_1, BB_1, CC_1$ đồng quy tại điểm $N$. Gọi $D, E, F$ lần lượt là hình chiếu vuông góc của $N$ lên $BC, CA, AB$. Gọi $R$ và $r$ là bán kính đường tròn ngoại tiếp và nội tiếp tam giác $ABC$ theo thứ tự. Chứng minh rằng:
$$\frac{S_{DEF}}{S_{ABC}} = \frac{r}{R}\left(1 - \frac{r}{R}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-04-t8-259.svg' | relative_url }}" alt="Hình vẽ bài T8/259">
  <figcaption>Hình vẽ minh họa bài T8/259 (điểm Nagel $N$ và tam giác bàn đạp $DEF$)</figcaption>
</figure>

**Lời giải 1** *(dựa theo Trần Tuấn Anh, Khánh Hòa; Phạm Quốc Hoàng, Hải Dương và một số bạn khác).*

Dễ tính được $AB_1 = BA_1 = p - c$, $BC_1 = CB_1 = p - a$ và $CA_1 = AC_1 = p - b$. Áp dụng định lí Mênêlauyt cho $\triangle ABA_1$ và cát tuyến $CNC_1$:
$$\frac{\overline{CB}}{\overline{CA_1}}\cdot \frac{\overline{NA_1}}{\overline{NA}}\cdot \frac{\overline{C_1 A}}{\overline{C_1 B}} = 1 \implies \frac{\overline{NA_1}}{\overline{NA}} = -\frac{p - a}{a}.$$
Vì $N \in [AA_1]$ nên:
$$\frac{NA_1}{AN} = \frac{p - a}{a} \implies \frac{NA_1}{AA_1} = \frac{p - a}{p}. \tag{1}$$

Mặt khác lại có:
$$\frac{NA_1}{AA_1} = \frac{ND}{h_a}. \tag{2}$$
Đặt $S = S_{ABC}$. Từ (1) và (2) suy ra:
$$ND = \frac{(p - a)h_a}{p} = \frac{2S(p - a)}{ap}, \quad NE = \frac{2S(p - b)}{bp}, \quad NF = \frac{2S(p - c)}{cp}.$$

Do đó:
$$S_{NEF} = \frac{1}{2} NE \cdot NF \sin(\pi - A) = \frac{1}{2} NE \cdot NF \sin A = \frac{S(p - b)(p - c)a^2}{4p^2 R^2}.$$
Đặt $S' = S_{DEF}$, cộng ba diện tích tương tự ta được:
$$\frac{S'}{S} = \frac{(p - b)(p - c)a^2 + (p - c)(p - a)b^2 + (p - a)(p - b)c^2}{4p^2 R^2} = \frac{T}{4p^2 R^2}. \tag{3}$$

Thay $2p = a + b + c$, $abc = 4RS$ và $S = pr$ vào tử số $T$:
$$\begin{aligned} 4T &= a^2(c + a - b)(a + b - c) + b^2(a + b - c)(b + c - a) + c^2(b + c - a)(c + a - b) \\ &= a^2\big[a^2 - (b - c)^2\big] + b^2\big[b^2 - (c - a)^2\big] + c^2\big[c^2 - (a - b)^2\big] \\ &= a^4 + b^4 + c^4 - 2(b^2 c^2 + c^2 a^2 + a^2 b^2) + 2abc(a + b + c) \\ &= 4pabc - 16S^2 = 4p(4RS) - 16S^2 = 16p^2 r(R - r). \end{aligned}$$
Thay vào (3), ta nhận được:
$$\frac{S'}{S} = \frac{r(R - r)}{R^2} = \frac{r}{R}\left(1 - \frac{r}{R}\right).$$

**Lời giải 2** *(của một số bạn).*

Trước hết sử dụng hệ thức diện tích tam giác bàn đạp $\dfrac{S'}{S} = \dfrac{1}{4}\left|1 - \dfrac{d^2}{R^2}\right|$ (đã nêu và chứng minh ở THTT số 251, tháng 5/1998), với $d = ON$ là khoảng cách từ tâm ngoại tiếp $O$ đến điểm Naghen $N$.

Tiếp theo chứng minh $ON = R - 2r$ bằng phương pháp vectơ: từ $(p - b)\overrightarrow{A_1 B} + (p - c)\overrightarrow{A_1 C} = \vec{0}$ và hai hệ thức tương tự, rút ra:
$$(p - a)\overrightarrow{NA} + (p - b)\overrightarrow{NB} + (p - c)\overrightarrow{NC} = \vec{0} \iff p\overrightarrow{ON} = (p - a)\overrightarrow{OA} + (p - b)\overrightarrow{OB} + (p - c)\overrightarrow{OC}.$$
Chọn $O$ trùng tâm ngoại tiếp ($OA = OB = OC = R$), tính được $ON^2 = (R - 2r)^2$. Vì $R \ge 2r$ nên $ON = R - 2r$, thay vào công thức trên thu được điều phải chứng minh.

**Nhận xét.** Lời giải hay là lời giải ngắn gọn và dùng tối thiểu kiến thức vượt SGK. Một số bạn dùng định lí Van-Ôben $\dfrac{AN}{NA_1} = \dfrac{AB_1}{B_1 C} + \dfrac{AC_1}{C_1 B} = \dfrac{a}{p - a}$ giúp thiết lập (1) nhanh hơn. Các bạn có lời giải tốt: Trần Ngọc Diệp (Hà Tây), Phạm Hồng Quân, Đào Văn Huy (Hải Dương), Lê Bảo Anh (Hải Phòng), Lê Anh Tuấn (Quảng Trị), Lê Thị Khánh Hiền (Khánh Hòa). *(Nguyễn Đăng Phất)*

## Bài L1/259

**Đề bài.** Khi ta chạm nhẹ vào tường một quả bóng, nó bị biến dạng như hình vẽ. Khi đó độ biến dạng $x$ của quả bóng là rất nhỏ so với bán kính $R$ của nó và có thể coi gần đúng là áp suất $p$ của không khí trong quả bóng không thay đổi trong quá trình va chạm. Bỏ qua độ đàn hồi của vỏ quả bóng. Hãy xác định thời gian va chạm giữa bóng và tường.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-04-l1-259.svg' | relative_url }}" alt="Hình vẽ bài L1/259">
  <figcaption>Quả bóng biến dạng khi va chạm vào tường (Bài L1/259)</figcaption>
</figure>

**Hướng dẫn giải.**
Khi bóng va chạm vào tường, có 3 lực tác dụng vào bóng: trọng lực $P$, phản lực vuông góc $N$ của tường và áp lực khí quyển $F_q$. Xét theo phương ngang, theo định luật II Niutơn:
$$F_q - N = m x''. \tag{1}$$

Kí hiệu $\vec{F}_b$ là áp lực của bóng lên tường (bỏ qua độ đàn hồi của vỏ bóng), ta có $F_b = pS = p\cdot \pi r^2$ (với $S$ là diện tích tiếp xúc, $r$ là bán kính hình tròn tiếp xúc), suy ra $N = F_b = p\cdot \pi r^2$.

Gọi $p_0$ là áp suất khí quyển. Xét các lực $\Delta \vec{f}$ của khí quyển lên các phần tử diện tích $\Delta s$ có độ lớn $\Delta f = p_0 \Delta s$. Áp lực khí quyển tác dụng lên hai phần $AA'$ và $BB'$ triệt tiêu nhau, chỉ còn lại áp lực lên chỏm cầu $A'IB'$ có hợp lực $\vec{F}_q$ hướng theo $IH$ và độ lớn $F_q = p_0 \cdot \pi r^2$.

Do đó $F_q - N = \pi r^2 (p_0 - p)$. Mặt khác $r^2 = x(2R - x) \approx 2Rx$ (vì $x \ll R$), suy ra $F_q - N = 2\pi R(p_0 - p)x$. Thay vào (1):
$$x'' + \frac{2\pi R(p - p_0)}{m} x = 0.$$
Bóng dao động điều hòa với chu kì:
$$T = 2\pi \sqrt{\frac{m}{2\pi R(p - p_0)}}.$$
Suy ra thời gian bóng va chạm vào tường là:
$$t = \frac{T}{2} = \sqrt{\frac{\pi m}{2R(p - p_0)}}.$$

**Nhận xét.** Các em có lời giải đầy đủ và đúng: Đặng Trần Trí (TP. Hồ Chí Minh), Lương Minh Đức, Võ Đình Khánh, Trần Tiến Dũng (Nghệ An), Nguyễn Văn Đồng (Quảng Bình), Đặng Ngọc Hiển (Đà Nẵng), Lê Thị Thu Phương (Vĩnh Phúc), Hồng Ngọc Tân (Trà Vinh), Nguyễn Thành Trung (Đồng Nai), Nguyễn Công Toàn (Hà Nội), Dương Quốc Đạt (Tây Ninh), Nguyễn Thị Hoàng Phương (Hà Nam). *(Mai Anh)*

## Bài L2/259

**Đề bài.** Một mạch điện được mắc như hình vẽ. Cho biết hiệu điện thế giữa hai đầu cuộn cảm được biểu diễn bằng phương trình $u_{NP} = 40\sqrt{6}\sin\omega t$; cường độ dòng điện hiệu dụng qua điện trở $R$ bằng $1\text{ A}$; cường độ dòng điện qua cuộn cảm nhanh pha $\dfrac{\pi}{6}$ so với hiệu điện thế giữa $M$ và $N$, nhưng chậm pha $\dfrac{\pi}{6}$ so với hiệu điện thế giữa $M$ và $P$. Tính $U_{MN}, U_{MP}, R, Z_L, Z_C$ và lập phương trình biểu diễn $u_{MP}, i_R, i_C$ và $i_L$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-04-l2-259-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/259">
  <figcaption>Sơ đồ mạch điện bài L2/259</figcaption>
</figure>

**Hướng dẫn giải.**
Dùng phương pháp giản đồ vectơ: lần lượt vẽ $\vec{U}_{NP}$, $\vec{I}_L$ (vuông góc với $\vec{U}_{NP}$), $\vec{U}_{MN}$ (hợp với $\vec{I}_L$ góc $\dfrac{\pi}{6}$), $\vec{I}_R$, $\vec{I}_C$ (vuông góc với $\vec{I}_R$), $\vec{U}_{MP}$ (hợp với $\vec{I}_L$ góc $\dfrac{\pi}{6}$ và $\vec{U}_{MP} = \vec{U}_{NP} + \vec{U}_{MN}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-04-l2-259-vecto.svg' | relative_url }}" alt="Giản đồ vectơ bài L2/259">
  <figcaption>Giản đồ vectơ mạch điện bài L2/259</figcaption>
</figure>

Nhận xét các vectơ liên tiếp hợp với nhau góc $\dfrac{\pi}{6}$. Từ hình vẽ suy ra:
$$U_{MN} = U_{NP} = U_{MP} = \frac{40\sqrt{6}}{\sqrt{2}} = 40\sqrt{3}\text{ (V)}.$$

Từ đó:
$$R = \frac{U_{MN}}{I_R} = 40\sqrt{3}\;\Omega, \qquad I_C = I_R \tan\frac{\pi}{6} = \frac{\sqrt{3}}{3}\text{ (A)},$$
$$Z_C = \frac{U_{MN}}{I_C} = 120\;\Omega, \qquad I_L = \frac{I_R}{\cos\dfrac{\pi}{6}} = \frac{2\sqrt{3}}{3}\text{ (A)},$$
$$Z_L = \frac{U_{NP}}{I_L} = 60\;\Omega.$$

Các phương trình biểu diễn:
$$\begin{aligned} u_{MN} &= 40\sqrt{6}\sin\left(\omega t - \frac{2\pi}{3}\right)\text{ (V)}, \\ u_{MP} &= 40\sqrt{6}\sin\left(\omega t - \frac{\pi}{3}\right)\text{ (V)}, \\ i_C &= \sqrt{\frac{2}{3}}\sin\left(\omega t - \frac{\pi}{6}\right)\text{ (A)}, \\ i_L &= 2\sqrt{\frac{2}{3}}\sin\left(\omega t - \frac{\pi}{2}\right)\text{ (A)}, \\ i_R &= \sqrt{2}\sin\left(\omega t - \frac{2\pi}{3}\right)\text{ (A)}. \end{aligned}$$

**Nhận xét.** Rất nhiều bạn trên cả nước có lời giải đầy đủ và đúng, tiêu biểu như Trần Quang Long, Hoàng Trường Minh (Thanh Hóa), Trần Văn Thật, Đỗ Văn Bảo (Vĩnh Phúc), Phạm Văn Lăng, Trần Tuấn Anh (Nam Định), Đặng Ngọc Hiển (Đà Nẵng), Nguyễn Huy Việt (Bắc Ninh), Hồng Ngọc Tân (Trà Vinh), Nguyễn Bá Lân (Quảng Ngãi), Hàng Quốc Hòa (Phú Yên), Phạm Hồng Phúc (Hải Dương), Đinh Văn Trung (Đắc Lắc), Đào Anh Đức, Trần Tiến Dũng (Nghệ An), Nguyễn Bình Khiêm (Sơn La), Thái Quang Nhật (Bình Thuận)... *(Mai Anh)*

## Các bài toán kỉ niệm 35 năm Tạp chí Toán học và Tuổi trẻ

### Bài T1/THCS

**Đề bài** *(Nguyễn Minh Đức, Hà Nội).* Giả sử $a, b, c$ là các số thực thỏa mãn $|a(b - c)| > |b^2 - ac| + |c^2 - ab|$ và phương trình $ax^2 + bx + c = 0$ có nghiệm thực. Chứng minh rằng phương trình trên có nghiệm thực dương nhỏ hơn $\sqrt{3} - 1$.

**Lời giải.**
Từ giả thiết dễ thấy $a \ne 0$.
- Gọi $s, t$ là hai nghiệm của phương trình $ax^2 + bx + c = 0$ ($s$ có thể bằng $t$). Chia hai vế bất đẳng thức giả thiết cho $a^2 > 0$:
  $$\left|\frac{b}{a} - \frac{c}{a}\right| > \left|\left(\frac{b}{a}\right)^2 - \frac{c}{a}\right| + \left|\left(\frac{c}{a}\right)^2 - \frac{b}{a}\right|.$$
  Áp dụng định lí Vi-ét ($-\frac{b}{a} = s + t$, $\frac{c}{a} = st$) suy ra:
  $$|s + t + st| > |s^2 + t^2 + st| + |s^2 t^2 + s + t| \ge st + s + t.$$
  Do đó $s + t + st < 0$, suy ra:
  $$-(s + t + st) > s^2 + t^2 + st + s^2 t^2 + s + t \implies 3 > (s + 1)^2 + (t + 1)^2 + (st + 1)^2. \tag{*}$$
- Ta chứng minh trong hai số $s, t$ có ít nhất một số dương. Giả sử trái lại $s \le 0, t \le 0$, khi đó $a, b, c$ cùng dấu. Từ giả thiết:
  $$|a(b - c)| > |b^2 - ac| + |-c^2 + ab| \ge |b^2 - ac - c^2 + ab| = |(a + b + c)(b - c)|,$$
  vô lí vì $a, b, c$ cùng dấu nên $|a + b + c| \ge |a|$.

Không mất tính tổng quát giả sử $s > 0$. Từ (*) suy ra $3 > (s + 1)^2$, từ đó $\sqrt{3} - 1 > s > 0$ (đpcm).

**Nhận xét.** Giải tốt bài này có các bạn: Đỗ Quang Khánh (Quảng Ninh), Lê Tuấn Thuận (Hà Tây), Nguyễn Tuấn Dương (Hải Dương), Đinh Thanh Tú (Hà Nội), Phùng Văn Thắng (Nam Định), Mai Văn Hà (Thanh Hóa), Nguyễn Hoa Cương (Khánh Hòa). *(VKT)*

### Bài T2/THCS

**Đề bài** *(Nguyễn Minh Hà, Hà Nội).* Cho đa giác đều $A_1 A_2 A_3 A_4 A_5 A_6 A_7$ và điểm $M$ bất kì. Chứng minh rằng:
$$MA_1 + MA_3 + MA_5 + MA_7 \ge MA_2 + MA_4 + MA_6.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-04-t2-thcs-ptoleme.svg' | relative_url }}" alt="Hình vẽ chứng minh định lí Ptôlêmê cho bài T2/THCS">
  <figcaption>Hình vẽ chứng minh định lí Ptôlêmê (Bài T2/THCS)</figcaption>
</figure>

**Lời giải.**
Trước hết ta chứng minh **Định lí Ptôlêmê**: Cho $\triangle ABC$ và điểm $D$ trên cùng một mặt phẳng thì:
$$AB \cdot CD + AD \cdot BC \ge AC \cdot BD.$$
Đẳng thức xảy ra khi $ABCD$ là tứ giác nội tiếp (tức $D$ thuộc cung $AC$ không chứa $B$ của đường tròn ngoại tiếp $\triangle ABC$).

*Chứng minh định lí:* Với 4 điểm $A, B, C, D$ không thẳng hàng, luôn có một điểm thuộc góc tạo bởi 3 điểm còn lại; không mất tổng quát giả sử $D$ thuộc góc $ABC$. Dựng tia $Bx$ trong góc $ABC$ sao cho $\widehat{CBx} = \widehat{ABD}$ (1). Trên tia $Bx$ lấy điểm $P$ sao cho $\widehat{BCP} = \widehat{ADB}$ (2).

Từ (1), (2) suy ra $\triangle ABD \sim \triangle PBC \implies \dfrac{AD}{PC} = \dfrac{BD}{BC} = \dfrac{AB}{PB}$ (3).

Từ (1) có $\widehat{ABP} = \widehat{DBC}$, kết hợp với (3) suy ra $\triangle ABP \sim \triangle DBC \implies \dfrac{AP}{DC} = \dfrac{AB}{DB}$ (4).

Từ (3) và (4) có $AB \cdot CD + AD \cdot BC = DB \cdot AP + BD \cdot PC$. Do $AP + PC \ge AC$ nên $AB \cdot CD + AD \cdot BC \ge BD \cdot AC$. Đẳng thức xảy ra khi $P$ trùng với giao điểm $N$ của $AC$ và $Bx$, tức $D$ trùng giao điểm $E$ của tia $BD$ với đường tròn ngoại tiếp $\triangle ABC$.

*Chứng minh bài toán:* Đặt $A_1 A_2 = a$, $A_1 A_3 = b$, $A_1 A_4 = c$. Áp dụng định lí Ptôlêmê:
- Cho $\triangle A_1 A_2 A_3$ và điểm $M$:
  $$(MA_1 + MA_3)a \ge MA_2 \cdot b. \tag{5}$$
- Cho $\triangle A_5 A_6 A_7$ và điểm $M$:
  $$(MA_5 + MA_7)a \ge MA_6 \cdot b. \tag{6}$$
Từ (5) và (6) có:
$$(MA_1 + MA_3 + MA_5 + MA_7)a \ge (MA_2 + MA_6)b. \tag{7}$$
- Cho $\triangle A_2 A_4 A_6$ và điểm $M$:
  $$(MA_2 + MA_6)b \ge MA_4 \cdot c. \tag{8}$$
Từ (7) và (8) suy ra:
$$(MA_1 + MA_3 + MA_5 + MA_7)a \ge MA_4 \cdot c. \tag{9}$$
Từ (7) và (9) rút ra:
$$(MA_1 + MA_3 + MA_5 + MA_7)a\left(\frac{1}{b} + \frac{1}{c}\right) \ge MA_2 + MA_4 + MA_6. \tag{10}$$

Áp dụng định lí Ptôlêmê cho tứ giác nội tiếp $A_1 A_3 A_4 A_5$ có $ab + ac = bc \iff a\left(\dfrac{1}{b} + \dfrac{1}{c}\right) = 1$. Thay vào (10) ta được:
$$MA_1 + MA_3 + MA_5 + MA_7 \ge MA_2 + MA_4 + MA_6.$$
Đẳng thức xảy ra khi các đẳng thức (5), (6), (8) đồng thời xảy ra, nghĩa là $M$ thuộc cung nhỏ $A_1 A_7$ của đường tròn ngoại tiếp đa giác đều $A_1 A_2 A_3 A_4 A_5 A_6 A_7$.

**Nhận xét.** Một số bạn không xét điều kiện đẳng thức hoặc kết luận chưa chặt. Các bạn có lời giải tốt: Lê Đình Tiến, Nguyễn Tuấn Dương, Ngô Xuân Bách, Vũ Thành Long (Hải Dương), Vũ Nhân, Phạm Đức Hiệp, Vũ Ngọc Minh (Hải Phòng), Lê Tuấn Thuận (Hà Tây), Phùng Văn Thắng (Nam Định), Lê Tâm (Hà Tĩnh). *(Việt Hải)*
