---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 479)"
slug: 10-giai-bai-ky-truoc-479
section: "Giải bài kỳ trước"
author: "Ban Biên tập & Cộng tác viên THTT"
issue: 483
month: "09"
year: 2017
magazine_pages: "26–34"
pages: [28, 29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/483/10-giai-bai-ky-truoc-479/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/479
*Sắp xếp các số từ $1$ đến $20$ vào một đường tròn sao cho tổng của hai số liền kề là một số nguyên tố.*

**Lời giải.** Tổng hai số liền kề $c = a + b < 40$ là số nguyên tố khi và chỉ khi $c$ không chia hết cho $2, 3, 5$:
- Hai số liền kề phải gồm một chẵn, một lẻ;
- Tổng không tận cùng bằng $5$;
- Tổng các chữ số không chia hết cho $3$.

Một số cách xếp thỏa mãn:
- **Cách 1 (Tác giả):** $9 - 20 - 11 - 18 - 13 - 16 - 15 - 14 - 17 - 12 - 19 - 10 - 1 - 2 - 3 - 8 - 5 - 6 - 7 - 4 - (9)$.
- **Cách 2 (Trịnh Đức Tuấn, 6A, THCS Nguyễn Chích, Thanh Hóa):** $3 - 20 - 11 - 18 - 19 - 12 - 17 - 14 - 15 - 16 - 13 - 10 - 9 - 8 - 5 - 6 - 7 - 4 - 1 - 2 - (3)$.
*(Việt Hải)*

## Bài T2/479
*Cho $\triangle ABC$ vuông tại $A$, $\widehat{ABC} < 45^\circ$. Trên nửa mặt phẳng bờ $AB$ chứa $C$ lấy $D, E$ sao cho $BD = BA$, $\widehat{DBA} = 90^\circ$, $\widehat{EBC} = \widehat{CBA}$ và $ED \perp BD$. Chứng minh $BE = AC + DE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-24-t2-479.svg' | relative_url }}" alt="Hình vẽ Bài T2/479">
  <figcaption>Hình vẽ Bài T2/479</figcaption>
</figure>

**Lời giải.** Từ $B$ kẻ đường vuông góc với $BC$ cắt $DE$ tại $F$. Do $\widehat{ABC} < 45^\circ$ nên $\widehat{ABC} < \widehat{ABE} < \widehat{ABD} = 90^\circ < \widehat{ABF}$, tức $D$ nằm giữa $E$ và $F$. Vì $\widehat{ABC} = \widehat{DBF}$ (cùng phụ $\widehat{CBD}$) và $BA = BD$ nên $\triangle ABC = \triangle DBF$ (cạnh góc vuông – góc nhọn), suy ra $AC = DF$ $(1)$ và $\widehat{ACB} = \widehat{DFB}$ $(2)$.

Lại có $AC \parallel BD$ nên $\widehat{ACB} = \widehat{CBD} = \widehat{CBE} + \widehat{EBD} = \widehat{DBF} + \widehat{EBD} = \widehat{EBF}$ $(3)$. Từ $(2)$ và $(3)$ suy ra $\triangle EBF$ cân tại $E$, nên $BE = EF = ED + DF = DE + AC$.
*(Nguyễn Thị Quỳnh Anh — Ghi nhận bạn Đỗ Lê Trung, 6A4, THCS Quang Trung, Thanh Hóa đã lập luận chặt chẽ vị trí các tia)*

## Bài T3/479
*Cho $x, y \in \mathbb{R}$ thỏa $x^2 + 2xy + 2y^2 = 1$. Tìm GTLN và GTNN của $P = x^4 + y^4 + (x+y)^4$.*

**Lời giải.** Biến đổi $P = 2(x^2 + xy + y^2)^2 = 2Q^2$ với $Q = x^2 + xy + y^2$.
- **Cách 1.** Từ $x^2 + 2xy + 2y^2 = 1$:
  $$Q = \frac{(x^2+2xy+2y^2)+x^2}{2} = \frac{1+x^2}{2} \ge \frac{1}{2}, \qquad Q = \frac{3(x^2+2xy+2y^2)-(x+2y)^2}{2} = \frac{3-(x+2y)^2}{2} \le \frac{3}{2}.$$
  Suy ra $\dfrac{1}{2} \le P \le \dfrac{9}{2}$.
  - $\min P = \dfrac{1}{2}$ khi $x = 0, y = \pm \dfrac{\sqrt{2}}{2}$.
  - $\max P = \dfrac{9}{2}$ khi $(x; y) = \left(\sqrt{2}; -\dfrac{\sqrt{2}}{2}\right)$ hoặc $\left(-\sqrt{2}; \dfrac{\sqrt{2}}{2}\right)$.
- **Cách 2.** Xét $y = 0 \Rightarrow Q = 1$; với $y \neq 0$ đặt $t = \dfrac{x}{y}$ thu được phương trình bậc hai $(Q-1)t^2 + (2Q-1)t + 2Q - 1 = 0$, xét $\Delta \ge 0 \Leftrightarrow (2Q-1)(3-2Q) \ge 0 \Leftrightarrow \dfrac{1}{2} \le Q \le \dfrac{3}{2}$.
*(Phạm Thị Bạch Ngọc — Nhiều học sinh tại Hà Nội, Thanh Hóa, Hà Tĩnh, Vĩnh Long, Phú Yên, Quảng Ngãi có lời giải tốt)*

## Bài T4/479
*Cho $\triangle ABC$ ($AB < AC$) ngoại tiếp $(O)$, $BC$ tiếp xúc $(O)$ tại $D$. Kẻ $OI \perp AD$ tại $I$. Tia $IO$ cắt trung trực $BC$ tại $K$. Chứng minh tứ giác $BIKC$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-25-t4-479.svg' | relative_url }}" alt="Hình vẽ Bài T4/479">
  <figcaption>Hình vẽ Bài T4/479</figcaption>
</figure>

**Lời giải.** Gọi $E, F$ là tiếp điểm của $(O)$ trên $CA, AB$. Do $A, E, O, I, F$ cùng thuộc đường tròn đường kính $AO$ nên $\widehat{AIF} = \widehat{AEF} = \widehat{AFE} = \widehat{AIE}$, tức $IA$ là phân giác $\widehat{EIF}$. Qua $B, C$ kẻ các đường song song $AD$ cắt các tia $IF, IE$ tại $P, Q$; gọi $L = AD \cap PQ$. Theo định lý Thales:
$$\frac{IP}{IQ} = \frac{LP}{LQ} = \frac{BD}{CD} = \frac{BF}{CE} = \frac{BF}{FA} \cdot \frac{EA}{EC} = \frac{BP}{AI} \cdot \frac{AI}{CQ} = \frac{BP}{CQ}.$$
Kết hợp $\widehat{BPI} = \widehat{PIA} = \widehat{AIE} = \widehat{EQC}$ suy ra $\triangle IPB \backsim \triangle IQC$ (c.g.c) $\Rightarrow \dfrac{IB}{IC} = \dfrac{BP}{CQ} = \dfrac{DB}{DC}$. Do đó $\widehat{BID} = \widehat{CID}$, kéo theo $\widehat{xIB} = \widehat{CIK}$ ($Ix$ là tia đối của $IK$). Gọi $K'$ là giao điểm thứ hai của $IO$ với $(BIC)$ thì $\widehat{K'BC} = \widehat{K'IC} = \widehat{xIB} = \widehat{K'CB}$, suy ra $K'$ thuộc trung trực $BC$, nên $K' \equiv K$. Vậy $BIKC$ nội tiếp.
*(Nguyễn Thanh Hồng)*

## Bài T5/479
*Giải phương trình $\dfrac{\sqrt{x^2+28x+4}}{x+2} + 8 = \dfrac{x+4}{\sqrt{x-1}} + 2x$ $(1)$.*

**Lời giải.** Điều kiện $x > 1$.
- **Cách 1.** Biến đổi tương đương $(1)$ thành tổng các biểu thức không âm:
  $$5\left(\sqrt[4]{x-1} - \frac{1}{\sqrt[4]{x-1}}\right)^2 + 2\left(\sqrt{x-1}-1\right)^2 + \frac{3(x-2)^2}{(x+2)\left[2(x+2)+\sqrt{x^2+28x+4}\right]} = 0 \Leftrightarrow x = 2.$$
- **Cách 2.** Đánh giá hai vế bằng AM–GM:
  $$\text{VP}(1) \ge \frac{x+4}{\frac{x-1+1}{2}} + 2x = 2 + \frac{8}{x} + 2x \ge 2 + 2\sqrt{16} = 10,$$
  $$\text{VT}(1) = \frac{\sqrt{4(x+2)^2 - 3(x-2)^2}}{x+2} + 8 \le 2 + 8 = 10.$$
  Dấu bằng đồng thời xảy ra khi và chỉ khi $x = 2$.
*(Trần Hữu Nam — Nhiều học sinh ở Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Vĩnh Long, Đồng Tháp giải tốt)*

## Bài T6/479
*Cho $a, b, c \ge 0$ thỏa $ab + bc + ca = 1$. Chứng minh $\sqrt{3} \le \sqrt{1+a^2} + \sqrt{1+b^2} + \sqrt{1+c^2} - a - b - c \le 2$.*

**Lời giải.** Đặt $a = \cot A, b = \cot B, c = \cot C$ với $A, B, C$ là ba góc của một tam giác ($A, B$ nhọn, $C = \pi - A - B$). Khi đó:
$$P = \sum \left(\frac{1}{\sin A} - \cot A\right) = \tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}.$$
Vì $\sum \tan\frac{A}{2}\tan\frac{B}{2} = 1$, ta có:
- $P^2 \ge 3\sum \tan\frac{A}{2}\tan\frac{B}{2} = 3 \Rightarrow P \ge \sqrt{3}$ (đạt được tại $a = b = c = \frac{1}{\sqrt{3}}$).
- Do $\tan\frac{A}{2}, \tan\frac{B}{2}, \tan\frac{C}{2} \le 1$, suy ra $P^2 = \sum \tan^2\frac{A}{2} + 2 \le P + 2 \Rightarrow (P+1)(P-2) \le 0 \Rightarrow P \le 2$.
*(Vũ Đình Hòa — Nhiều học sinh tại Long An, Vĩnh Long, Bến Tre, Tiền Giang, Quảng Trị, Thanh Hóa, Huế, Quảng Bình, Nam Định, Nghệ An giải tốt)*

## Bài T7/479
*Giải hệ phương trình*
$$\begin{cases} x^8 = 21y + 13 \\ (x^3+y^3)^3(x^4+y^4)^4 = \dfrac{(x+y)^{25}}{2^{18}}. \end{cases}$$

**Lời giải.** Phương trình thứ hai viết lại:
$$(x+y)^3\left[(x^2-xy+y^2)^3(x^4+y^4)^4 - \frac{(x+y)^{22}}{2^{18}}\right] = 0.$$
- **TH1:** $x + y = 0 \Rightarrow y = -x$. Thay vào phương trình đầu: $x^8 + 21x - 13 = (x^2+x-1)(x^6-x^5+2x^4-3x^3+5x^2-8x+13) = 0$. Nhân tử bậc $6$ luôn dương, nên $x = \dfrac{-1\pm\sqrt{5}}{2}$.
- **TH2:** Ta chứng minh $(x^2-xy+y^2)^3 \ge \dfrac{(x+y)^6}{2^6}$ và $(x^4+y^4)^4 \ge \dfrac{(x+y)^{16}}{2^{12}}$, nhân lại cho dấu bằng khi và chỉ khi $x = y$. Thay vào phương trình đầu: $x^8 - 21x - 13 = (x^2-x-1)(x^6+x^5+2x^4+3x^3+5x^2+8x+13) = 0 \Leftrightarrow x = \dfrac{1\pm\sqrt{5}}{2}$.

Vậy hệ có $4$ nghiệm $(x; y)$: $\left(\dfrac{-1-\sqrt{5}}{2}; \dfrac{1+\sqrt{5}}{2}\right)$, $\left(\dfrac{-1+\sqrt{5}}{2}; \dfrac{1-\sqrt{5}}{2}\right)$, $\left(\dfrac{1-\sqrt{5}}{2}; \dfrac{1-\sqrt{5}}{2}\right)$, $\left(\dfrac{1+\sqrt{5}}{2}; \dfrac{1+\sqrt{5}}{2}\right)$.
*(Nguyễn Anh Dũng — Tuyên dương học sinh tại Quảng Bình, Quảng Trị, Nghệ An, Sóc Trăng, Vĩnh Long, Bình Phước, Long An, Bến Tre, Hà Nội, Nam Định, Thanh Hóa)*

## Bài T8/479
*Cho $\triangle ABC$ và điểm $P$ bên trong. $E = BP \cap AC$, $F = CP \cap AB$, $K = AP \cap EF$, $H$ là hình chiếu của $K$ trên $BC$. Lấy $M \in AF$, $N = MK \cap PE$. Chứng minh $\widehat{KHM} = \widehat{KHN}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-26-t8-479.svg' | relative_url }}" alt="Hình vẽ Bài T8/479">
  <figcaption>Hình vẽ Bài T8/479</figcaption>
</figure>

**Lời giải.** Gọi $R = BK \cap AC$. Do $AP, BR, EF$ đồng quy tại $K$ nên $(AERC) = -1 \Rightarrow B(AERC) = -1$.
- **Trường hợp 1 ($MN \parallel BC$):** Từ $B(AERC) = -1$ và $MN \parallel BC$ suy ra $K$ là trung điểm $MN$. Do $HK \perp MN$ nên $\triangle HMN$ cân tại $H$, tức $\widehat{KHM} = \widehat{KHN}$.
- **Trường hợp 2 ($MN$ cắt $BC$ tại $Q$):** Chiếu xuyên tâm $B$ lên đường thẳng $MQ$ được $(MNKQ) = -1 \Rightarrow H(MNKQ) = -1$. Kết hợp $HK \perp HQ$ suy ra $HK$ là phân giác $\widehat{MHN}$, hay $\widehat{KHM} = \widehat{KHN}$.
*(Hồ Quang Vinh — Nhiều bạn tại Lào Cai, Hà Nội, Vĩnh Phúc, Bắc Ninh, Nam Định, Nghệ An, Quảng Bình, Thừa Thiên Huế, Quảng Nam, Sóc Trăng, Bình Phước, An Giang, Bến Tre, Long An, Vĩnh Long giải tốt)*

## Bài T9/479
*Cho song ánh $f: \mathbb{N}^* \to \mathbb{N}^*$. Chứng minh tồn tại $a < b < c < d \in \mathbb{N}^*$ sao cho $f(a) + f(d) = f(b) + f(c)$.*

**Lời giải.** Với mỗi $n \in \mathbb{N}^*$, đặt $g(n)$ là số nguyên dương nhỏ nhất sao cho $f(g(n)) > f(i)$ với mọi $i = 1, \dots, n$ (tồn tại do $f$ toàn ánh). Chọn $a \in \mathbb{N}^*$ bất kỳ, đặt $b = g(a)$, $c = g(b)$. Khi đó $a < b < c$ và $f(a) < f(b) < f(c)$, nên $f(b) + f(c) - f(a) > f(c)$. Vì $f$ toàn ánh, tồn tại $d \in \mathbb{N}^*$ sao cho $f(d) = f(b) + f(c) - f(a) > f(c)$. Do cách chọn $c = g(b)$, ta phải có $d > c$. *(Chỉ cần giả thiết $f$ toàn ánh.)*
*(Nguyễn Minh Đức — Khen ngợi các bạn Đỗ Trung Phương, Nguyễn Hùng Sơn, Trần Minh Hiếu, Hồ Anh, Trương Minh Tuệ, Lê Thành Lâm, Lâm Quốc Bảo)*

## Bài T10/479
*Cho dãy số nguyên dương $(u_n)$ thỏa $0 \le u_{m+n} - u_m - u_n \le 2$ với mọi $m, n \ge 1$. Chứng minh tồn tại $a_1, a_2 > 0$ sao cho $\lfloor a_1 n \rfloor + \lfloor a_2 n \rfloor - 1 \le u_n \le \lfloor a_1 n \rfloor + \lfloor a_2 n \rfloor + 1$ với mọi $n \le 2017$.*

**Lời giải** *(Đỗ Trung Phương, 11A1, THPT chuyên Vĩnh Phúc)*. Bằng quy nạp theo $m + n$, ta chứng minh $m u_n < n(u_m + 2)$ với mọi $m, n \in \mathbb{N}^*$ $(1)$:
- Với $m + n = 2$: $u_1 < u_1 + 2$ (đúng).
- Với $m > n$: theo GTQN $(m-n)u_n < n(u_{m-n}+2)$ và từ đề bài $n(u_n+u_{m-n}) \le n u_m$, cộng lại được $m u_n < n(u_m+2)$.
- Với $m < n$: theo GTQN $m u_{n-m} < (n-m)(u_m+2)$ và $m u_n \le m(u_{n-m}+u_m+2)$, cộng lại được $m u_n < n(u_m+2)$.

Từ $(1)$ suy ra $\dfrac{u_n}{n} < \dfrac{u_m+2}{m}$ với mọi $m, n$. Đặt $K = \max_{1 \le n \le 2017}\left(\dfrac{u_n}{n} - 1\right)$ và $L = \min_{1 \le n \le 2017}\left(\dfrac{u_n+2}{n} - 1\right)$ thì $0 \le K < L$. Chọn $a_1 = 1$ và $a_2 \in (K, L)$. Với mọi $1 \le n \le 2017$:
- $a_2 n < u_n + 2 - n \Rightarrow \lfloor a_2 n \rfloor \le u_n - n + 1 \Rightarrow \lfloor a_1 n \rfloor + \lfloor a_2 n \rfloor - 1 \le u_n$.
- $a_2 n > u_n - n \Rightarrow \lfloor a_2 n \rfloor \ge u_n - n \Rightarrow \lfloor a_1 n \rfloor + \lfloor a_2 n \rfloor + 1 \ge u_n + 1 > u_n$.
*(Đặng Hùng Thắng)*

## Bài T11/479
*Tìm tất cả hàm số $f$ liên tục trên $(-2016; +\infty)$ thỏa mãn:*
$$f(x+2016) = f\left(\frac{x+2017}{x+2018}\right) + \frac{x^2+4033x+4066271}{x+2018}, \qquad \forall x > -2016.$$

**Lời giải.** Đặt $t = x + 2016 > 0$ và $g(t) = f(t) - t$. Phương trình trở thành:
$$g(t) = g\left(\frac{t+1}{t+2}\right), \qquad \forall t > 0.$$
Với $a > 0$ bất kỳ, xét dãy $x_1 = a$, $x_{n+1} = \dfrac{x_n+1}{x_n+2}$. Dãy $(x_n)$ hội tụ về $b = \dfrac{-1+\sqrt{5}}{2}$ vì $|x_{n+1} - b| = \dfrac{|x_n - b|}{(x_n+2)(b+2)} \le \dfrac{1}{4}|x_n - b|$. Do $g$ liên tục trên $(0; +\infty)$, ta có $g(a) = \lim_{n \to \infty} g(x_n) = g(b) = c$ (hằng số). Vậy $f(x) = x + c$ với mọi $x > -2016$.
*(Như Hoàng — Ghi nhận các bạn Hồ Anh, Trần Minh Hiếu, Nguyễn Lê Phi Long)*

## Bài T12/479
*Cho đường tròn $(O)$ với dây $BC$ cố định, $A \in (O)$ thay đổi sao cho $\triangle ABC$ nhọn và $AB < AC$. Lấy $D \in AC$ sao cho $AB = AD$, $BD$ cắt $(O)$ tại $E \neq B$. Gọi $H$ là hình chiếu của $E$ lên $AC$, $M$ là hình chiếu của $D$ lên $AE$. Đường tròn $(AMH)$ cắt $(O)$ tại $K$, $N$ là hình chiếu của $K$ trên $AB$.*
*a) Chứng minh $MN$ đi qua trung điểm $I$ của $BD$.*
*b) Đường tròn $(BCD)$ cắt $(AMH)$ tại $P, Q$. Chứng minh trung điểm $PQ$ luôn thuộc một đường thẳng cố định khi $A$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-27-t12-479.svg' | relative_url }}" alt="Hình vẽ Bài T12/479">
  <figcaption>Hình vẽ Bài T12/479</figcaption>
</figure>

**Lời giải.** Dùng bổ đề đường thẳng Simson.
a) Gọi $K' = DM \cap EH$. Do $\widehat{K'MA} = \widehat{K'HA} = 90^\circ$ nên $K' \in (AMH)$ và $AK'$ là đường kính của $(AMH)$, suy ra $BD \perp AK'$. Kết hợp $AB = AD$ và $AC \perp EK'$ cho $(AB, AK') \equiv (AK', AC) \equiv (EB, EK') \pmod{\pi}$, suy ra $K' \in (O)$, tức $K' \equiv K$. Vì $I$ là hình chiếu của $K$ trên $BE$, còn $N, M$ là hình chiếu của $K$ trên $AB, AE$, theo đường thẳng Simson của $K$ ứng với $\triangle ABE$ thì $M, I, N$ thẳng hàng.
b) Gọi $L$ là trung điểm $AK$, tức tâm của $(AMH)$. Do $(EK, ED) \equiv (EK, EB) \equiv (AK, AB) \equiv (AC, AK) \equiv (EC, EK) \pmod{\pi}$ và $EK \perp DC$, $EK$ là trung trực $DC$; đồng thời $AK$ là trung trực $BD$, suy ra $K$ là tâm của $(BCD)$. Ba trục đẳng phương $AK, BC, PQ$ của các cặp đường tròn $(L), (O), (K)$ đồng quy tại $S$. Vì $AK \equiv LK$ là đường nối tâm của $(L)$ và $(K)$ nên $S$ chính là trung điểm $PQ$, nằm trên đường thẳng $BC$ cố định.
*(Nguyễn Minh Hà — Rất nhiều bạn ở Lào Cai, Nam Định, Thanh Hóa, Nghệ An, Quảng Bình, Huế, Quảng Nam, Phú Yên, Bình Phước, Long An, Bến Tre, An Giang giải đúng)*

## Bài L1/479
*Cho đoạn mạch $AB$ gồm $R_1 = 30\,\Omega$, tụ điện $C$, $R_2$ và cuộn cảm thuần $L$ mắc nối tiếp (các điểm $A - R_1 - M - C - N - R_2 - O - L - B$). Điện áp xoay chiều $U = 150\text{ V}$, $f = 50\text{ Hz}$ cho công suất $P = 500\text{ W}$. Khi nối tắt cuộn cảm $L$, điện áp hiệu dụng trên $AM$ và $MO$ đều bằng $50\sqrt{3}\text{ V}$. Tìm $L$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-28-l1-479-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/479">
  <figcaption>Sơ đồ mạch điện Bài L1/479</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-29-l1-479-vector.svg' | relative_url }}" alt="Giản đồ vectơ Bài L1/479">
  <figcaption>Giản đồ vectơ khi nối tắt cuộn cảm</figcaption>
</figure>

**Lời giải.** Khi nối tắt cuộn cảm, từ giản đồ vectơ có $\sin\dfrac{\beta}{2} = \dfrac{U}{2U_{R_1}} = \dfrac{\sqrt{3}}{2} \Rightarrow \beta = \dfrac{2\pi}{3}$ và $\alpha = \dfrac{\pi}{3}$. Vì $U_{R_1} = U_{MO} \Rightarrow Z_{MO} = R_1 = 30\,\Omega$, nên $R_2 = Z_{MO}\cos\dfrac{\pi}{3} = 15\,\Omega$ và $Z_C = 15\sqrt{3}\,\Omega$.

Khi chưa nối tắt cuộn cảm: $I = \sqrt{\dfrac{P}{R_1+R_2}} = \sqrt{\dfrac{500}{45}} = \dfrac{10}{3}\text{ A} \Rightarrow Z = \dfrac{U}{I} = 45\,\Omega = R_1 + R_2$. Suy ra cộng hưởng: $Z_L = Z_C = 15\sqrt{3}\,\Omega \Rightarrow L = \dfrac{3\sqrt{3}}{20\pi}\text{ (H)}$.
*(Đinh Thị Thái Quỳnh — Chúc mừng bạn Nguyễn Thanh Huyền, 11 Toán 2, THPT chuyên Lê Hồng Phong, Nam Định)*

## Bài L2/479
*Lò xo nhẹ độ cứng $k$ treo thẳng đứng $N \ge 3$ vật nhỏ khối lượng $m_1, \dots, m_N$ nối bằng dây nhẹ không giãn. Lần 1 đốt dây giữa $N$ và $N-1$; khi lò xo giãn cực đại lần 2 đốt dây giữa $N-1$ và $N-2$; cứ thế đến lần $N-1$.*
*a) Tìm điều kiện để sau mỗi lần đốt dây, các vật còn lại đều dao động điều hòa.*
*b) Với $N = 4$, $m_1 = m_2 = m_0$ và $m_3, m_4$ lấy giá trị lớn nhất có thể, tìm biên độ dao động khi chỉ còn vật $m_1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-30-l2-479.svg' | relative_url }}" alt="Hệ lò xo treo N vật Bài L2/479">
  <figcaption>Hệ lò xo treo $N$ vật trong Bài L2/479</figcaption>
</figure>

**Lời giải.**
a) Để các dây luôn căng, sau lần đốt thứ nhất biên độ $A_1 = \dfrac{m_N g}{k}$ phải không vượt quá độ giãn cân bằng mới $\dfrac{(m_1+\dots+m_{N-1})g}{k}$, tức $m_N \le m_1 + \dots + m_{N-1}$. Tương tự cho các lần đốt $2, \dots, N-2$ (lần $N-1$ chỉ còn một vật nối trực tiếp lò xo nên không cần điều kiện):
$$m_3 \le m_1 + m_2,\quad m_4 \le 2(m_1+m_2),\quad \dots,\quad m_n \le 2^{n-3}(m_1+m_2).$$
b) Với $N = 4$: $\max m_3 = 2m_0$, $\max m_4 = 4m_0$. Biên độ dao động cuối cùng của $m_1$ là:
$$A = \frac{(m_2 + \max m_3 + \max m_4)g}{k} = \frac{7m_0 g}{k}.$$
*(Nguyễn Xuân Quang — Lưu ý bản in gốc in nhầm mẫu số là $4$ thay cho $k$)*
