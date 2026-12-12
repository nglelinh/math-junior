---
layout: thtt_article
title: "Giải bài kỳ trước (Số 484)"
slug: 09-giai-bai-ky-truoc-484
section: "Giải bài kỳ trước"
author: "Ban Biên tập THTT"
issue: 488
month: "02"
year: 2018
magazine_pages: "26–34"
pages: "26–34"
lang: vi
permalink: /thtt/488/09-giai-bai-ky-truoc-484/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/484

*Tính tổng $A = 3 + 4 + 6 + 9 + 13 + 18 + \dots + 4953$ (với $a_{n+1} = a_n + n, n \in \mathbb{N}^*$).*

**Lời giải.** Cộng dồn các đẳng thức cho $a_{n+1} = 3 + \dfrac{n(n + 1)}{2}$. Từ $a_{n+1} = 4953 \Rightarrow n(n + 1) = 99\cdot 100 \Rightarrow n = 99$ ($100$ số hạng). Ta có $2A = 100\cdot 6 + (1\cdot 2 + 2\cdot 3 + \dots + 99\cdot 100) = 600 + \dfrac{99\cdot 100\cdot 101}{3} = 333900 \Rightarrow A = 166950$. *(Việt Hải)*

## Bài T2/484

*Tìm các số tự nhiên $x, y$ thỏa mãn $(1 + x!)(1 + y!) = (x + y)!$.*

**Lời giải.** Với $x = 0$: $2(1 + y!) = y!$ (loại). Với $x = 1$: $2(1 + y!) = (y + 1)! \Rightarrow y = 2$. Với $x \ge 2$: $(x + y)!$ chẵn, $1 + x!$ lẻ nên $1 + y!$ chẵn $\Rightarrow y = 1 \Rightarrow x = 2$. Nghiệm: $(1; 2)$ và $(2; 1)$. *(Nguyễn Thị Trường)*

## Bài T3/484

*Trong mỗi ô bàn cờ $8 \times 8$ đặt một số viên sỏi sao cho tổng số sỏi trong mỗi hàng và mỗi cột đều chẵn. Chứng minh tổng số sỏi trên các ô đen là số chẵn.*

**Lời giải.** Đánh số hàng, cột $1..8$; giả sử $(1, 1)$ màu đen. Gọi $A, B, C$ lần lượt là tổng số sỏi ở ô (chẵn, chẵn), (lẻ, lẻ), (chẵn, lẻ). Ta có $A + C \equiv 0 \pmod 2$ và $B + C \equiv 0 \pmod 2$, nên tổng sỏi trên các ô đen là $A + B = (A + C) + (B + C) - 2C \equiv 0 \pmod 2$. *(Vũ Đình Hòa)*

## Bài T4/484

*Cho hình chữ nhật $ABCD$ có $AB = BC\sqrt{2}$, $M \in CD$ ($M \ne D$). Kẻ $BI \perp AM$ tại $I$. Giao điểm của $CI, DI$ với $AB$ là $E, F$. Chứng minh $AE, BF, AB$ là ba cạnh tam giác vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/figures/hinh-09-01.svg' | relative_url }}" alt="Hình minh họa Bài T4/484">
</figure>

**Lời giải.** Gọi $N = BI \cap CD$, đặt $DM = x, DN = y, BC = a$. Từ $\triangle ADM \sim \triangle NCB \Rightarrow x(a\sqrt{2} + y) = a^2$. Do đó $MC^2 + ND^2 = (a\sqrt{2} - x)^2 + y^2 = (x + y)^2 = MN^2$. Theo định lí Thales: $\dfrac{AE}{MC} = \dfrac{BF}{ND} = \dfrac{AB}{MN} \Rightarrow AE^2 + BF^2 = AB^2$. *(Nguyễn Thanh Hồng)*

## Bài T5/484

*Giải phương trình $2x^4 - 8x^3 + 60x^2 - 104x - 240 = 0$.*

**Lời giải.** PT $\Leftrightarrow x^4 - 4x^3 + 30x^2 - 52x - 120 = 0 \Leftrightarrow (x^2 - 2x - 4)(x^2 - 2x + 30) = 0 \Leftrightarrow x = 1 \pm \sqrt{5}$. *(Nguyễn Anh Dũng)*

## Bài T6/484

*Giải phương trình $3\sqrt{x^2 + y^2 - 2x - 4y + 5} + 2\sqrt{5x^2 + 5y^2 + 10x + 50y + 130} + \sqrt{5x^2 + 5y^2 - 30x + 45} = \sqrt{102x^2 + 102y^2 - 204x + 204y + 1360}$.*

**Lời giải.** Áp dụng Bunyakovsky: $\text{VT} \le \sqrt{(3^2 + 20 + 5)(3x^2 + 3y^2 - 6x + 6y + 40)} = \text{VP}$. Dấu bằng xảy ra khi $\dfrac{x^2 + y^2 - 2x - 4y + 5}{9} = \dfrac{x^2 + y^2 + 2x + 10y + 26}{20} = \dfrac{x^2 + y^2 - 6x + 9}{5}$, giải hệ thu được $(x; y) = (1; -1)$ và $\left(\dfrac{2887}{337}; \dfrac{377}{337}\right)$. *(Phạm Thị Bạch Ngọc)*

## Bài T7/484

*Chứng minh với mọi số nguyên dương $n \ge 2$: $\ln\dfrac{n + 1}{2} < \dfrac{1}{2} + \dfrac{1}{3} + \dots + \dfrac{1}{n} < \log_2\dfrac{n + 1}{2}$.*

**Lời giải.** Theo AM–GM: $\sqrt[k]{2} = \sqrt[k]{2\cdot 1\cdots 1} < \dfrac{k + 1}{k}$, nhân theo $k = 2..n$ được $2^{\frac{1}{2} + \dots + \frac{1}{n}} < \dfrac{n + 1}{2} \Rightarrow \sum_{k=2}^n \dfrac{1}{k} < \log_2\dfrac{n + 1}{2}$. Mặt khác $\ln\left(1 + \dfrac{1}{k}\right) < \dfrac{1}{k}$, cộng từ $2$ đến $n$ được $\ln\dfrac{n + 1}{2} < \sum_{k=2}^n \dfrac{1}{k}$. Từ đó suy ra $\lim\sum_{k=2}^n \dfrac{1}{k} = +\infty$. *(Trần Hữu Nam)*

## Bài T8/484

*Đường tròn $(I)$ nội tiếp $\triangle ABC$ tiếp xúc $BC, CA, AB$ tại $D, E, F$. Kẻ $DG \perp EF$ ($G \in EF$), $J$ là trung điểm $DG$, $EJ$ cắt $(I)$ tại $H$. Gọi $K$ là tâm ngoại tiếp $\triangle FGH$. Chứng minh $IK \parallel BH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/figures/hinh-09-02.svg' | relative_url }}" alt="Hình minh họa Bài T8/484">
</figure>

**Lời giải.** Kẻ đường kính $FM$ của $(I)$, ta có $EM \perp EF \Rightarrow EM \parallel GD$. Vì $J$ là trung điểm $GD$ nên chùm $(EM, EJ, ED, EG)$ điều hòa, suy ra tứ giác $MHFD$ điều hòa. Do đó tiếp tuyến tại $F, D$ của $(I)$ cắt nhau trên $MH$, tức $B, M, H$ thẳng hàng $\Rightarrow FH \perp BH$. Mà $IK$ là trung trực $FH \Rightarrow IK \perp FH$, nên $IK \parallel BH$. *(Hồ Quang Vinh)*

## Bài T9/484

*Cho $x, y, z > 0$ thỏa $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{16}{x + y + z}$. Tìm $\min P = \dfrac{x}{y} + \dfrac{y}{z} + \dfrac{z}{x}$.*

**Lời giải.** Đặt $a = \dfrac{y}{x}, b = \dfrac{z}{y}, c = \dfrac{x}{z} \Rightarrow abc = 1$, $P = ab + bc + ca$, và $a + b + c + ab + bc + ca = 13$. Suy ra $15 = (a + 1)(b + 1)(c + 1) \ge (a + 1)\left(\dfrac{1}{\sqrt{a}} + 1\right)^2 \Rightarrow a \le q = \dfrac{7 + 3\sqrt{5}}{2}$. Tương tự $b, c \le q$. Từ $(q - a)(q - b)(q - c) \ge 0$ suy ra $q^3 - 13q^2 + (q^2 + q)P - 1 \ge 0 \Rightarrow P \ge \dfrac{13 - \sqrt{5}}{2}$. Dấu bằng đạt tại $(x; y; z) = \left(\dfrac{3 + \sqrt{5}}{2}t; t; \dfrac{3 - \sqrt{5}}{2}t\right)$ và các hoán vị vòng quanh. *(Nguyễn Minh Đức)*

## Bài T10/484

*Gọi $f(n)$ là tổng bình phương các ước dương của $n$. Tìm $n \in \mathbb{N}^*$ sao cho $\displaystyle\sum_{k=1}^n f(k) \ge \frac{10n^3 + 15n^2 + 2n}{24}$.*

**Lời giải.** Đổi thứ tự lấy tổng: $T_n = \sum_{k=1}^n k^2\left\lfloor\dfrac{n}{k}\right\rfloor = \dfrac{n^2(n + 1)}{2} - \sum_{k=1}^n k r_k$ ($r_k = n \bmod k$).
- Nếu $n = 2m + 1$ lẻ: $S_n \ge \sum_{k=m+1}^{2m} k(2m + 1 - k) = \dfrac{n^3 - n}{12} \Rightarrow T_n < \dfrac{10n^3 + 15n^2 + 2n}{24}$ (loại).
- Nếu $n = 2m$ chẵn: $S_n \ge \dfrac{n(n - 2)(2n + 1)}{24} \Rightarrow T_n \le \dfrac{10n^3 + 15n^2 + 2n}{24}$. Đẳng thức xảy ra khi $2m$ chia hết cho mọi $1, 2, \dots, m$, chỉ thỏa mãn với $n \in \{2, 4, 6\}$. *(Đặng Hùng Thắng)*

## Bài T11/484

*Cho $x_1 = 1, x_2 = \dfrac{1}{2}$, $x_{n+2}x_n = x_{n+1}^2 + 4^{-n}$ ($n \in \mathbb{N}^*$). Tính $\displaystyle\lim_{n \to +\infty}(3 - \sqrt{5})^n x_n$.*

**Lời giải.** Trừ hai hệ thức liên tiếp thu được $\dfrac{x_{n+1}}{x_n} = \dfrac{\frac{1}{4}x_n + x_{n+2}}{\frac{1}{4}x_{n-1} + x_{n+1}}$, suy ra $4x_{n+2} - 6x_{n+1} + x_n = 0$. Giải phương trình sai phân tuyến tính:
$$x_n = \frac{10 - 4\sqrt{5}}{5}\left(\frac{3 + \sqrt{5}}{4}\right)^n + \frac{10 + 4\sqrt{5}}{5}\left(\frac{3 - \sqrt{5}}{4}\right)^n \Rightarrow \lim_{n \to +\infty}(3 - \sqrt{5})^n x_n = \frac{10 - 4\sqrt{5}}{5}.$$
*(Nguyễn Văn Mậu)*

## Bài T12/484

*Cho $\triangle ABC$ nội tiếp $(O)$, tâm nội tiếp $I$. $AI$ cắt $BC, (O)$ tại $A_1, A_2$; tương tự có $B_1, B_2, C_1, C_2$. Giao của $B_1C_1$ với $B_2C_2$ là $A_3$; tương tự $B_3, C_3$. Chứng minh $A_3, B_3, C_3$ thuộc một đường thẳng vuông góc $OI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/figures/hinh-09-03.svg' | relative_url }}" alt="Hình minh họa Bài T12/484">
</figure>

**Lời giải.** Áp dụng định lí Pascal cho lục giác suy biến $\binom{ABC_2}{B_2CA}$, ta có $B_1, C_1$ và giao điểm $AA \cap B_2C_2$ thẳng hàng, tức $A_3 A$ tiếp xúc $(O)$. Theo bổ đề quen thuộc ($B_2C_2$ là trung trực $AI$), $A_3 A = A_3 I$, nên $\mathcal{P}_{A_3/(O)} = A_3 A^2 = A_3 I^2 = \mathcal{P}_{A_3/(I, 0)}$. Tương tự với $B_3, C_3$, vậy $A_3, B_3, C_3$ nằm trên trục đẳng phương của $(O)$ và $(I, 0)$, vuông góc với $OI$. *(Nguyễn Minh Hà)*

## Bài L1/484

*Gia tốc pháp tuyến của chim bay theo quỹ đạo ném xiên ở độ cao bằng nửa độ cao cực đại.*

**Lời giải.** Từ bảo toàn cơ năng $\dfrac{mv_0^2}{2} = \dfrac{mgh_{\max}}{2} + \dfrac{mv^2}{2}$ với $h_{\max} = \dfrac{v_0^2\sin^2\alpha}{2g}$ và $v_0\cos\alpha = v\cos\beta$, kết hợp $a_{\text{đá}} = \dfrac{v^2}{R} = g\cos\beta$ suy ra:
$$a_n = \frac{v_0^2}{R} = \frac{g\cos\alpha}{\left[1 - \frac{\sin^2\alpha}{2}\right]^{3/2}}.$$
*(Nguyễn Xuân Quang)*

### Bài L2/484

**Đề bài.** Cho đoạn mạch điện xoay chiều gồm điện trở thuần $R$, cuộn cảm thuần có độ tự cảm $L$ và tụ điện có điện dung $C$ mắc nối tiếp. Cho biết $L = CR^2$. Thay đổi tần số góc của điện áp người ta tìm được hai giá trị là $\omega_1 = 50\pi\text{ (rad/s)}$ và $\omega_2 = 80\pi\text{ (rad/s)}$ ứng với hệ số công suất của đoạn mạch có giá trị bằng nhau. Với hai giá trị bằng nhau đó hãy xác định hệ số công suất của đoạn mạch.

**Lời giải.** Từ giả thiết ta có: với mọi $\omega$ thì
$$Z_L = \frac{R^2}{Z_C} \Rightarrow U_{RL} \perp U_{RC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/figures/hinh-09-04.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/484">
  <figcaption>Giản đồ vectơ cho hai trạng thái tần số góc $\omega_1$ và $\omega_2$ có cùng hệ số công suất.</figcaption>
</figure>

Từ giản đồ vectơ ta có hệ số công suất trong hai trường hợp bằng nhau nên $U_R = U\cos\varphi = \text{hằng số}$. Ta có:
$$\begin{cases} \tan\varphi_1 = \dfrac{Z_{C_1} - Z_{L_1}}{R} \\[6pt] \tan\varphi_2 = \dfrac{Z_{L_2} - Z_{C_2}}{R} \end{cases}$$
$$\Rightarrow Z_{C_1} - Z_{L_1} = Z_{L_2} - Z_{C_2} \Rightarrow Z_{L_1} + Z_{L_2} = Z_{C_1} + Z_{C_2}$$
$$\Rightarrow Z_{L_1} + \frac{8}{5}Z_{L_1} = Z_{C_1} + \frac{5}{8}Z_{C_1} \Rightarrow Z_{L_1} = \frac{5}{8}Z_{C_1}$$
$$\Rightarrow R^2 = Z_{L_1}Z_{C_1} = \frac{5}{8}Z_{C_1}^2 \Rightarrow R = \sqrt{\frac{5}{8}}\,Z_{C_1}$$
$$\Rightarrow \tan\varphi_1 = \frac{Z_{C_1} - \dfrac{5}{8}Z_{C_1}}{\sqrt{\dfrac{5}{8}}\,Z_{C_1}} = \frac{3}{\sqrt{40}}$$
$$\Rightarrow \cos\varphi_1 = \frac{2\sqrt{10}}{7}.$$

*Nhận xét.* Chúc mừng các bạn đã có lời giải đúng đề ra kì này (Phan Trần Hướng, Trương Xuân Như Ngọc – THPT chuyên Quốc học Huế; Nguyễn Thị Diễm Ly – THPT Dương Quảng Hàm, Hưng Yên; Nguyễn Đặng Sơn – THPT Nam Sách, Hải Dương).

*Đinh Thị Thái Quỳnh*
