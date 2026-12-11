---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 251)"
slug: "02-giai-bai-ky-truoc-251"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 255
month: "09"
year: 1998
magazine_pages: "2–10"
pages: "2–10"
lang: vi
permalink: /thtt/255/02-giai-bai-ky-truoc-251/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/251

**Đề bài:** Tìm tích $xyz$ biết
$$\begin{cases} x^2 + y^2 + z^2 = 1 \\ x^3 + y^3 + z^3 = 1 \end{cases}$$

**Lời giải.** *(của đa số các bạn)*

Vì $x^2 + y^2 + z^2 = 1$ nên $|x| \le 1$, $|y| \le 1$ và $|z| \le 1$.

Ta có $(x^2 + y^2 + z^2) - (x^3 + y^3 + z^3) = 0 \Rightarrow x^2(1 - x) + y^2(1 - y) + z^2(1 - z) = 0$.

Vì $x^2(1 - x) \ge 0$, $y^2(1 - y) \ge 0$, $z^2(1 - z) \ge 0$ nên suy ra:
$$\begin{cases} x^2(1 - x) = 0 \\ y^2(1 - y) = 0 \\ z^2(1 - z) = 0 \end{cases}$$

Nếu $x \ne 0, y \ne 0, z \ne 0$ thì từ hệ trên suy ra $x = y = z = 1$, mâu thuẫn với $x^2 + y^2 + z^2 = 1$. Vậy phải có một số bằng $0$. Do đó $xyz = 0$.

**Nhận xét.** Những bạn có lời giải tốt: Đinh Nho Nam (9B Đặng Thai Mai, Vinh, Nghệ An), Trần Thu Lan (7A1 Phong Châu, Phú Thọ), Trịnh Hải Hà (9B Đông Sơn, Hải Phòng), Nguyễn Văn Tiến (9A Gia Lương, Bắc Ninh), Vũ Anh Tuấn (7A Nguyễn Trãi, Hải Dương), Phạm Văn Tiến (9C Quang Trung, Thanh Hóa), Lưu Đức Trung (8/14 Thái Nguyên, Nha Trang).

*ĐẶNG HÙNG THẮNG*

## Bài T2/251

**Đề bài:** Tìm giá trị bé nhất của $n \in \mathbb{N}$ sao cho số $n^2 + n + 1$ phân tích được thành tích $4$ số nguyên tố.

**Lời giải.** *(của Lương Thế Nhân, 9A chuyên Bạc Liêu)*

Giả sử $n^2 + n + 1 = p_1 p_2 p_3 p_4$ với $p_1, p_2, p_3, p_4$ là $4$ số nguyên tố và $p_1 \le p_2 \le p_3 \le p_4$. Vì $n^2 + n + 1 = n(n + 1) + 1$ nên $p_1, p_2, p_3, p_4$ là các số nguyên tố lẻ và vì tìm $n$ bé nhất nên giả sử $p_1 \ge 3$.

Mặt khác $n(n + 1)$ sẽ tận cùng là $0, 2, 6$ nên $n^2 + n + 1$ sẽ tận cùng là $1, 3, 7$, nghĩa là $n^2 + n + 1 \not\vdots 5$. Vậy $p_2, p_3, p_4 \ne 5$.

Với $p_1 = 3$ ta có $n^2 + n + 1 = 3 p_2 p_3 p_4$ hay $n^2 + n + 1 \vdots 3$, suy ra $n = 3k + 1$ ($k \in \mathbb{N}$).

Nên $3k^2 + 3k + 1 = p_2 p_3 p_4$. Vì $3k^2 + 3k + 1 \not\vdots 3$ suy ra $p_2 \ge 7$.

Với $p_2 = 7$ ta có $3k^2 + 3k + 1 = 7 p_3 p_4$; $3k^2 + 3k + 1 \vdots 7$, suy ra $k = 7t + 1$ hoặc $k = 7t + 5$. Vì tìm $n$ bé nhất nên ta chọn $k = 7t + 1$. Với $k = 7t + 1$ ta có $21t^2 + 9t + 1 = p_3 p_4$.

Ta có thể chọn $p_3 = p_2 = 7$. Khi đó $21t^2 + 9t + 1 = 7p_4$.

Nhưng từ $21t^2 + 9t + 1 \vdots 7$ suy ra $t = 7m + 3$ ($m \in \mathbb{N}$). Vậy có:
$$n = 3[7(7m + 3) + 1] + 1 = 147m + 67.$$

Vì tìm $n$ bé nhất nên ta chọn $n = 67$. Với $n = 67$ ta có $n^2 + n + 1 = 67^2 + 67 + 1 = 3 \cdot 7 \cdot 7 \cdot 31$. Ta thấy $n = 67$ thỏa mãn điều kiện của đầu bài.

**Nhận xét.** Các bạn có lời giải đúng: Nguyễn Thị Hồng Phượng, Nguyễn Hoàng Gia, Nguyễn Văn Phúc (8A PTCS Vĩnh Tường, Vĩnh Phúc); Nguyễn Hoàng Thạch (9C THCS Ngọc Lâm, Gia Lâm, Hà Nội); Nguyễn Phương Ngọc (9B NK Trần Phú), Vũ Thanh Bình, Phạm Đức Hiệp (8T Chu Văn An, Hải Phòng); Vũ Đức Nghĩa (9B THCS Đông Cương, Thanh Hóa).

*TỐ NGUYÊN*

## Bài T3/251

**Đề bài:** Giải phương trình
$$6x^4 + 8x^2 + 6 = (x^4 + 2x^2 + 1)(1 + 4y - y^2) \quad (*)$$

**Lời giải.** *(của nhiều bạn)*

Vì $x^4 + 2x^2 + 1 = (x^2 + 1)^2 > 0$ với mọi $x$ nên:
$$(*) \Leftrightarrow \frac{6x^4 + 8x^2 + 6}{x^4 + 2x^2 + 1} = -y^2 + 4y + 1.$$

Ta có:
$$\frac{6x^4 + 8x^2 + 6}{x^4 + 2x^2 + 1} = \frac{5(x^4 + 2x^2 + 1) + (x^2 - 1)^2}{x^4 + 2x^2 + 1} = 5 + \left(\frac{x^2 - 1}{x^2 + 1}\right)^2 \ge 5 \quad \text{với mọi } x \quad (1)$$

Mặt khác:
$$-y^2 + 4y + 1 = 5 - (y - 2)^2 \le 5 \quad \text{với mọi } y \quad (2)$$

Từ (1) và (2) suy ra:
$$(*) \Leftrightarrow \begin{cases} \left(\dfrac{x^2 - 1}{x^2 + 1}\right)^2 = 0 \\ (y - 2)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = \pm 1 \\ y = 2 \end{cases}$$

Vậy nghiệm $(x; y) \in \{(1; 2); (-1; 2)\}$.

**Nhận xét.**
1. Gần 500 bạn gửi lời giải về, chỉ có 32 bạn giải sai (kết luận phương trình vô nghiệm, thiếu nghiệm, tính sai nghiệm...).
2. Các bạn lưu ý khi diễn đạt về nghiệm của phương trình hai ẩn, mỗi nghiệm là một cặp số $(x; y)$. Ở bài trên có thể viết như kết luận trên, hoặc viết $\begin{cases} x = \pm 1 \\ y = 2 \end{cases}$ hay là $\left[\begin{aligned} &\begin{cases} x = 1 \\ y = 2 \end{cases} \\ &\begin{cases} x = -1 \\ y = 2 \end{cases} \end{aligned}\right.$.

*L.T.N*

## Bài T4/251

**Đề bài:** Gọi $(O, r)$ là đường tròn nội tiếp $\triangle ABC$, $M$ là trung điểm $BC$. $MO$ cắt đường cao $AH$ của $\triangle ABC$ tại $I$. Chứng minh rằng $AI = r$.

**Lời giải.**

*Cách 1.* Giả sử đường tròn tâm $O$ tiếp xúc với các cạnh $BC, AB, AC$ lần lượt tại $K, T, V$ và $KE$ là đường kính. Đường thẳng qua $E$ và song song với $BC$ cắt $AB$ và $AC$ lần lượt tại $P$ và $Q$ thì $PQ$ là tiếp tuyến của đường tròn. Tia $AE$ cắt $BC$ tại $F$ (hình 1). Kí hiệu $AB + BC + CA = 2p$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-t4-251-h1.svg' | relative_url }}" alt="Hình 1 lời giải bài T4/251">
  <figcaption>Hình 1 (Bài T4/251)</figcaption>
</figure>

Áp dụng định lí Talet có:
$$\frac{AQ}{AC} = \frac{EQ}{FC} = \frac{AQ + EQ}{AC + FC} = \frac{AV}{AC + FC} \quad (1)$$
$$\frac{AQ}{AC} = \frac{AP}{AB} = \frac{PQ}{BC} = \frac{AQ + AP + PQ}{AC + AB + BC} = \frac{AT + AV}{2p} = \frac{2AV}{2p} = \frac{AV}{p} \quad (2)$$

Từ (1), (2) suy ra $FC = p - AC$ (3).

Mặt khác $2BK = 2p - 2AC$ nên $BK = p - AC$ (4).

Từ (3), (4) có $FC = BK$, suy ra $MK = MF$. Từ đó $MO$ là đường trung bình của $\triangle EKF$ nên $MO \parallel EF$, do đó $AIOE$ là hình bình hành, suy ra $AI = OE = r$.

*Cách 2.* Tia $OA$ cắt đường tròn ngoại tiếp $\triangle ABC$ tại điểm $D$ (hình 2) thì $DB = DC$ nên $MD \perp BC$ và $MD \parallel AH$. Áp dụng định lí Talet có:
$$\frac{AI}{MD} = \frac{AO}{OD} \quad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-t4-251-h2.svg' | relative_url }}" alt="Hình 2 lời giải bài T4/251">
  <figcaption>Hình 2 (Bài T4/251)</figcaption>
</figure>

Ta có $\angle BOD = \angle BAO + \angle ABO = \angle CBD + \angle OBC = \angle OBD$, suy ra $OD = BD$ (2).

Gọi $T$ là tiếp điểm của $AB$ với đường tròn tâm $O$, ta có $\triangle AOT \sim \triangle BDM$ (g-g) nên $\dfrac{AO}{BD} = \dfrac{OT}{MD}$ (3).

Từ (1), (2), (3) suy ra $\dfrac{AI}{MD} = \dfrac{AO}{OD} = \dfrac{AO}{BD} = \dfrac{OT}{MD}$ nên $AI = OT = r$.

*Cách 3.* Đặt $AB = c, AC = b, BC = a$ và $a + b + c = 2p$. Giả sử $AC > AB$, lúc đó $H$ và $K$ đều nằm trên tia $MB$ (hình 1).

Ta có:
$$b^2 - c^2 = HC^2 - HB^2 = (HC + HB)(HC - HB) = 2a \cdot MH \quad (1)$$

Chú ý điều này đúng trong cả 2 trường hợp: điểm $H$ nằm giữa $B, M$ hoặc điểm $B$ nằm giữa $H, M$. Từ đó:
$$MK = KC - MC = p - AB - \frac{BC}{2} = \frac{b - c}{2} \quad (2)$$

Từ (1), (2) có:
$$\frac{MH}{MK} = \frac{b^2 - c^2}{2a} \cdot \frac{2}{b - c} = \frac{b + c}{a} \quad (3)$$

Mặt khác $AH \cdot a = 2S = r(a + b + c)$ *(chú ý: trong bản in ghi nhầm là $2r(a+b+c)$, thực chất $2S = r(a+b+c)$ nên $\dfrac{AH}{r} = \dfrac{a+b+c}{a}$)* nên:
$$\frac{AH}{r} = \frac{a + b + c}{a} = 1 + \frac{b + c}{a} \quad (4)$$

Từ (3), (4) có:
$$\frac{AI}{r} = \frac{AH - HI}{r} = \frac{AH}{r} - \frac{HI}{OK} = \frac{AH}{r} - \frac{MH}{MK} = 1 + \frac{b + c}{a} - \frac{b + c}{a} = 1,$$
do đó $AI = r$.

**Nhận xét.**
1. Trong 169 bài gửi tới Tòa soạn có 165 lời giải đúng. Nhiều bạn nhận xét rằng kết luận không đúng nếu $AB = AC$, tuy nhiên trong đề bài khi cho tia $MO$ cắt $AH$ tại điểm $I$ là ngụ ý biết $AM$ và $AH$ không trùng nhau.
2. Một số bạn chứng minh $\triangle OEQ \sim \triangle CKO$ và $\triangle OEP \sim \triangle BKO$ suy ra $EQ \cdot KC = EP \cdot KB = r^2$ nên $A, E, F$ thẳng hàng (xem hình 1) rồi xét tiếp như ở cách 1. Một số bạn chọn trước điểm $F$ chẳng hạn $F$ là tiếp điểm của $BC$ với đường tròn bàng tiếp $\triangle ABC$, hoặc lấy $CF = BK$ (xem hình 1), sau đó chứng minh $A, E, F$ thẳng hàng rồi lập luận tiếp như ở cách 1.
3. Một số bạn giải theo cách 3 không chú ý đến vị trí tương đối của ba điểm $B, H, M$: khi góc $B$ nhọn thì điểm $H$ nằm giữa hai điểm $B$ và $M$, lúc đó $BM = BH + HM$; khi góc $B$ tù thì điểm $B$ nằm giữa $H$ và $M$, lúc đó $BM = HM - HB$; tuy nhiên với $b > c$ công thức $b^2 - c^2 = 2a \cdot MH$ vẫn đúng cho cả hai trường hợp trên.
4. Ngoài các cách giải nêu trên có cách xét diện tích của Lê Minh Đức (THCS Lê Quý Đôn, Hải Dương); cách dùng phân giác trong của Nguyễn Đình Hòa (THCS Việt Trì, Phú Thọ); cách tạo tam giác đồng dạng của Nguyễn Tiến Cường (THCS Lê Hồng Phong, Yên Bái). Nhiều bạn có 2 hoặc 3 cách giải hay (như Trần Thái An Nghĩa – Quảng Ngãi, Nguyễn Tuấn Dương – Hải Dương, Ngô Quang Vịnh – Bắc Giang, Lưu Anh Tú – Nghệ An...) và nhiều bạn ở các tỉnh thành có lời giải tốt.

*VIỆT HẢI*

## Bài T5/251

**Đề bài:** Từ điểm $M$ ở bên ngoài đường tròn $(O, R)$ kẻ cát tuyến $MAB$ của đường tròn đó. Trung trực của $MB$ cắt đường tròn tại $P, Q$. Khi cát tuyến $MAB$ quay xung quanh $M$ tìm tập hợp $H$ trung điểm của $PQ$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-t5-251.svg' | relative_url }}" alt="Hình vẽ bài T5/251 quỹ tích trung điểm H của PQ">
  <figcaption>Hình vẽ bài T5/251</figcaption>
</figure>

- **Phần thuận.** Đặt $I, K$ tương ứng là trung điểm của $MB, AB$ *(trong bản in ghi nhầm $I$ là trung điểm của $MA$, đúng là $I$ là trung điểm của $MB$)*. Rõ ràng $OHIK$ là hình chữ nhật, do đó $OH = IK = IB - KB = \dfrac{MB}{2} - \dfrac{AB}{2} = \dfrac{MA}{2}$. Đặt $C$ là trung điểm của $MO$, ta có $\triangle HOC \sim \triangle AMO$. Suy ra:
  $$\frac{CH}{OA} = \frac{OH}{MA} = \frac{1}{2} \text{ hay } CH = \frac{R}{2}.$$
  Vậy $H$ thuộc đường tròn tâm $C$ bán kính $\dfrac{R}{2}$.

  *Giới hạn:* $\angle CHO = \angle OAM \ge 90^\circ$ do đó $H$ chỉ nằm trên cung $H_0 H_1$ của đường tròn $\left(C, \dfrac{R}{2}\right)$ với $H_0, H_1$ là giao của $\left(C, \dfrac{R}{2}\right)$ với đường tròn đường kính $CO$.

- **Phần đảo.** Lấy điểm $H$ bất kì thuộc cung $H_0 H_1$ nói trên. Qua $H$ kẻ đường thẳng vuông góc với $OH$ cắt $(O, R)$ tại $P$ và $Q$. Dựng bán kính $OA$ của $(O, R)$ thỏa mãn các điều kiện: $OA$ và $CH$ nằm trên 2 nửa mặt phẳng cách nhau bởi $MO$ và $\angle AOM = \angle HCO$. $MA$ cắt $PQ$ tại $I$ và cắt $(O, R)$ tại điểm thứ hai $B$. Hiển nhiên $H$ là trung điểm của $PQ$ và $\triangle HCO \sim \triangle AOM$. Từ đó $OH = \dfrac{1}{2} MA$ và $\angle AMO = \angle HOC$. Suy ra $MA \parallel HO$, do đó $MA \perp PQ$ (tại $I$).

  Từ $O$ hạ $OK \perp AB$ thì $OHIK$ là hình chữ nhật nên $IK = HO = \dfrac{MA}{2}$; $KB = \dfrac{AB}{2}$.

  Do đó $IB = IK + KB = \dfrac{MA}{2} + \dfrac{AB}{2} = \dfrac{MB}{2}$, tức $I$ là trung điểm của $MB$. Vậy $PQ$ là trung trực của $MB$.

**Kết luận:** Quỹ tích của $H$ trung điểm $PQ$ khi $MAB$ quay xung quanh $M$ là cung $H_0 H_1$ thuộc đường tròn $\left(C, \dfrac{R}{2}\right)$.

*Chú ý:* Quỹ tích trên chỉ tồn tại khi điểm $M$ không nằm ngoài đường tròn tâm $O$, bán kính $3R$. Đặc biệt nếu $M$ nằm trên đường tròn $(O, 3R)$ thì quỹ tích suy biến thành $1$ điểm duy nhất.

**Nhận xét.** Giải tốt bài này có nhiều bạn thuộc các tỉnh thành: Lào Cai, Yên Bái, Thái Nguyên, Hòa Bình, Vĩnh Phúc, Hải Dương, Bắc Ninh, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Thừa Thiên – Huế, Quảng Nam, Quảng Ngãi, Bình Định, Khánh Hòa, Đắc Lắc, Cà Mau (tiêu biểu như Nguyễn Đức Cường – Lào Cai, Lê Minh Đức – Hải Dương, Nguyễn Hoàng Thạch – Hà Nội, Tống Anh Quân – Nam Định, Trần Đình Khiêm – Thừa Thiên – Huế, Phạm Chí Thanh – Cà Mau...).

*VKT*

## Bài T6/251

**Đề bài:** Cho dãy $\{x_n\}$ xác định như sau:
$$x_1 = 7; \quad x_2 = 50; \quad x_{n+1} = 4x_n + 5x_{n-1} - 1975.$$
Chứng minh rằng $x_{1996} \vdots 1997$.

**Lời giải.** *(của bạn Bùi Thu Cúc, 11A PTCT-ĐHSP Hà Nội)*

Xét dãy $\{y_n\}$ với $y_1 = 7, y_2 = 50$,
$$y_{n+1} = 4y_n + 5y_{n-1} + 22.$$
Dễ thấy $y_n \equiv x_n \pmod{1997}$. Do đó chỉ cần chứng minh $y_{1996} \equiv 0 \pmod{1997}$.

Ta có:
$$4y_{n+1} + 11 = 4(4y_n + 11) + 5(4y_{n-1} + 11).$$
Đặt $z_n = 4y_n + 11$ ta được $z_{n+1} = 4z_n + 5z_{n-1}$ với $z_1 = 39, z_2 = 211$. Dùng phương trình đặc trưng của dãy truy hồi cấp 2 ta tìm được:
$$z_n = \frac{8(-1)^n + 25 \cdot 5^n}{3} \Rightarrow z_{1996} = \frac{8 + 25 \cdot 5^{1996}}{3}.$$

Theo định lí Fecma $5^{1996} \equiv 1 \pmod{1997}$.
Vậy $8 + 25 \cdot 5^{1996} \equiv 33 \pmod{1997}$
$$\Rightarrow 3z_{1996} \equiv 33 \pmod{1997} \Rightarrow z_{1996} \equiv 11 \pmod{1997} \Rightarrow 4y_{1996} \equiv 0 \pmod{1997} \Rightarrow y_{1996} \equiv 0 \pmod{1997} \text{ (đpcm)}.$$

**Nhận xét.**
1. Có thể tìm được công thức tổng quát của dãy $x_n$ bằng cách đặt $u_n = x_n - \dfrac{1975}{8} \Rightarrow u_{n+1} = 4u_n + 5u_{n-1}$ và từ đó:
   $$x_{1996} = \frac{-1747 \cdot 5^{1996} + 49675}{120} \Rightarrow 120 x_{1996} = -1747(5^{1996} - 1) + 1997 \cdot 24 \vdots 1997,$$
   do đó $x_{1996} \vdots 1997$, như bạn Dương Quang Huy (11A1 PTTH chuyên Yên Bái) và một số bạn khác.
2. Một số bạn mắc sai lầm khi thừa nhận rằng $x_n \equiv x_{n+1996} \pmod{1997}$.
3. Các bạn có lời giải tốt: Trần Đại Nghĩa (Hải Dương), Nguyễn Trường Sinh (Thanh Hóa), Lê Thị Thanh An (Vĩnh Phúc), Nguyễn Thanh Tuấn (Đà Nẵng), Đào Thị Chi (Bắc Giang), Đặng Hoàng Minh Hiếu (Thái Bình), Đào Thị Mỹ Châu (Quảng Trị), Cao Minh Quang (Vĩnh Long), Trần Tuấn Anh (Khánh Hòa), Lê Huyền Đức (Bà Rịa – Vũng Tàu).

*ĐẶNG HÙNG THẮNG*

## Bài T7/251

**Đề bài:** Cho phương trình bậc ba $x^3 - px^2 + qx - p = 0$ (1) với $p > 0, q > 0$. Chứng minh rằng nếu (1) có $3$ nghiệm thực thì ta có:
$$p \ge \left(\frac{1}{4} + \frac{\sqrt{2}}{8}\right)(q + 3) \quad (2)$$

**Lời giải.** Đa số các bạn đều phát hiện ra rằng bất đẳng thức (2) không đúng trong nhiều trường hợp, chẳng hạn theo bạn Cao Thế Thụ (11A chuyên Vĩnh Phúc), chọn $p = \dfrac{180}{19}, q = \dfrac{461}{19}$ thì (1) có $3$ nghiệm $x_1 = 4; x_2 = 5; x_3 = \dfrac{9}{19}$ và (2) không xảy ra.

Xin sửa lại đề bài như sau:

> Cho phương trình bậc ba $x^3 - px^2 + qx - p = 0$ (3) với $p > 0, q > 0$. Chứng minh rằng nếu phương trình (3) có $3$ nghiệm $\ge 1$ thì:
> $$p \ge \left(\frac{1}{4} + \frac{\sqrt{2}}{8}\right)(q + 3) \quad (4)$$

*(Chú ý: trong bản in tại (4) ghi nhầm $p + 3$, thực chất theo bước biến đổi ngay bên dưới phải là $q + 3$.)*

**Lời giải.** *(của các bạn Nguyễn Sơn Hà, 11A Yên Mô, Ninh Bình; Đỗ Quang Dương, 11T Hoàng Văn Thụ, Hòa Bình; Trần Chí Hòa, 11CT Đồng Hới, Quảng Bình; Nguyễn Đức Mạnh, 12A Cổ Loa, Hà Nội)*

Giả sử (3) có $3$ nghiệm thực $x_1, x_2, x_3$ ($x_1 \le x_2 \le x_3$) thì $x_1 + x_2 + x_3 = x_1 x_2 x_3 = p$; $x_1 x_2 + x_2 x_3 + x_3 x_1 = q$, suy ra tồn tại $\triangle ABC$ sao cho $x_1 = \operatorname{tg} A, x_2 = \operatorname{tg} B, x_3 = \operatorname{tg} C$ ($\dfrac{\pi}{4} \le A, B, C < \dfrac{\pi}{2}$) và (4) có dạng:
$$\operatorname{tg} A \operatorname{tg} B \operatorname{tg} C \ge \left(\frac{1}{4} + \frac{\sqrt{2}}{8}\right)(\operatorname{tg} A \operatorname{tg} B + \operatorname{tg} B \operatorname{tg} C + \operatorname{tg} C \operatorname{tg} A + 3)$$
$$\Leftrightarrow 8 - 4\sqrt{2} \ge \operatorname{cotg} A + \operatorname{cotg} B + \operatorname{cotg} C + 3\operatorname{cotg} A \operatorname{cotg} B \operatorname{cotg} C \quad (5)$$

Gọi vế phải của (5) là $T$. Khi đó:
$$T = \operatorname{cotg} A + \frac{2\sin A}{\cos(B - C) + \cos A} + 3\operatorname{cotg} A \frac{\cos(B - C) - \cos A}{\cos(B - C) + \cos A}$$
$$\le \operatorname{cotg} A + \frac{2\sin A}{1 + \cos A} + 3\operatorname{cotg} A \frac{1 - \cos A}{1 + \cos A}$$
Hay:
$$T \le \frac{1}{2\operatorname{tg}\dfrac{A}{2}} + 3\operatorname{tg}\frac{A}{2} - \frac{3}{2}\operatorname{tg}^3\frac{A}{2}.$$

Đặt $\operatorname{tg}\dfrac{A}{2} = t$ thì $\sqrt{2} - 1 \le t \le \dfrac{1}{\sqrt{3}}$ (do $\dfrac{\pi}{4} \le A \le B \le C$).

Xét hàm số $f(t) = \dfrac{1}{2t} + 3t - \dfrac{3}{2}t^3$. Ta thấy $f'(t) \le 0$ trong đoạn $\left[\sqrt{2} - 1, \dfrac{1}{\sqrt{3}}\right]$. Từ đó $f(t)$ nghịch biến và ta có ngay đpcm.

*NGUYỄN VĂN MẬU*

## Bài T8/251

**Đề bài:** Tìm tất cả các hàm $f$ liên tục trên đoạn $\left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$ và thỏa mãn điều kiện:
$$1996 f(x) - \frac{1997}{1998} f\left(\frac{x}{1999}\right) = 1996 x^{2000} \quad \forall x \in \left[-\frac{1}{12}; \frac{1}{6}\right].$$

**Lời giải.**

Đặt:
$$a = \frac{1996 \times 1998 \times 1999^{2000}}{1996 \times 1998 \times 1999^{2000} - 1997} \quad (*)$$

Xét hàm số $g(x) = f(x) - a x^{2000}$, $\forall x \in \left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$.

Từ đẳng thức của đề bài ta có:
$$1996 g(x) - \frac{1997}{1998} g\left(\frac{x}{1999}\right) = 0 \quad \forall x \in \left[-\frac{1}{12}; \frac{1}{6}\right]$$
$$\Leftrightarrow g(x) = \frac{1997}{1996 \times 1998} g\left(\frac{x}{1999}\right) \quad \forall x \in \left[-\frac{1}{12}; \frac{1}{6}\right] \quad (1)$$

Vì $\forall x \in \left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$ ta luôn có $\dfrac{x}{1999^n} \in \left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$ $\forall n \in \mathbb{N}$ nên từ (1) dễ dàng suy ra:
$$g(x) = \left(\frac{1997}{1996 \times 1998}\right)^n g\left(\frac{x}{1999^n}\right) \quad \forall x \in \left[-\frac{1}{12}; \frac{1}{6}\right], \; \forall n \in \mathbb{N} \quad (2)$$

Vì hàm $f$ liên tục trên $\left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$ nên hàm $g$ cũng liên tục trên $\left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$. Suy ra, với mỗi $x \in \left[-\dfrac{1}{12}; \dfrac{1}{6}\right]$ ta có:
$$\lim_{n \to \infty} g\left(\frac{x}{1999^n}\right) = g\left(\lim_{n \to \infty} \frac{x}{1999^n}\right) = g(0) \quad (3)$$

Cho $x = 0$ từ (1) ta được $g(0) = 0$ (4).

Từ (2), (3), (4), với lưu ý rằng $\lim_{n \to \infty} \left(\dfrac{1997}{1996 \times 1998}\right)^n = 0$ ta được:
$$g(x) = 0 \quad \forall x \in \left[-\frac{1}{12}; \frac{1}{6}\right].$$

Suy ra:
$$f(x) = a x^{2000} \quad \forall x \in \left[-\frac{1}{12}; \frac{1}{6}\right] \quad (5)$$

Thử lại, dễ thấy hàm $f(x)$ được xác định như trên thỏa mãn các điều kiện của đề bài.

Vậy có duy nhất hàm $f$ cần tìm, đó là hàm được xác định theo (5), trong đó $a$ được xác định theo $(*)$.

**Nhận xét.**
1. Nhiều bạn cho lời giải sai vì không hiểu đúng khái niệm hàm tuần hoàn và hàm tuần hoàn nhân tính.
2. Không ít bạn quên thử lại hàm tìm được!
3. Các bạn có lời giải đúng: Vũ Anh Hải (Hà Giang), Nguyễn Đức Mạnh, Lê Hải Bình (Hà Nội), Phạm Hoàng Hiệp, Vũ Văn Tâm, Bùi Duy Cường, Trần Đại Nghĩa, Trịnh Ngọc Liên, Lê Văn Hiệp (Hải Dương), Đỗ Quang Dương (Hòa Bình), Trần Chí Hòa (Quảng Bình), Nguyễn Trường Sinh, Lê Xuân Trung (Thanh Hóa), Đinh Trung Hiếu (Thừa Thiên – Huế), Đỗ Trung Kiên (Vĩnh Phúc).

*NGUYỄN KHẮC MINH*

## Bài T9/251

**Đề bài:** Bên trong đường tròn $(\mathcal{C})$ bán kính $1$ người ta đặt một số hữu hạn các hình tròn nhỏ mà tổng độ dài các đường kính của chúng bằng $3995$. Cho $MN$ là một dây cung bất kì của $(\mathcal{C})$. Chứng minh rằng ta có thể dựng được một đường thẳng song song với $MN$ và cắt ít nhất $1998$ hình tròn nhỏ.

**Lời giải.**

Dựng đường kính $AB$ của $(\mathcal{C})$ mà $AB \perp MN$. Chiếu vuông góc các hình tròn nhỏ lên $AB$ ta được hình chiếu của mỗi hình tròn nhỏ là một đoạn thẳng có độ dài bằng đường kính của hình tròn đó. Do tất cả các hình tròn nhỏ đều nằm trong $(\mathcal{C})$ nên tất cả các đoạn thẳng – hình chiếu đều bị chứa trong đoạn thẳng $AB$. Vì số hình tròn nhỏ là hữu hạn nên ta có hữu hạn đoạn thẳng – hình chiếu. Lần lượt, theo chiều từ $A$ đến $B$, kí hiệu các đầu mút của các đoạn thẳng – hình chiếu bởi $A_1, A_2, \dots, A_n$ (một điểm $A_i, i = \overline{1, n}$, có thể là đầu mút chung của nhiều đoạn thẳng – hình chiếu). Với mỗi $i = \overline{1, n-1}$, gọi $l_i$ là số đoạn thẳng – hình chiếu chứa đoạn thẳng $A_i A_{i+1}$. Từ giả thiết của bài ra ta có:
$$\sum_{i=1}^{n-1} A_i A_{i+1} \le AB = 2,$$
$$\sum_{i=1}^{n-1} l_i A_i A_{i+1} = 3995.$$

Từ đó suy ra $\exists i \in \{1, 2, \dots, n-1\}$ mà $l_i \ge 1998$, vì nếu ngược lại, $l_i \le 1997$ $\forall i \in \{1, 2, \dots, n-1\}$ thì:
$$\sum_{i=1}^{n-1} l_i A_i A_{i+1} \le 1997 \sum_{i=1}^{n-1} A_i A_{i+1} \le 1997 \times 2 < 3995.$$

Như vậy, tồn tại đoạn thẳng $A_i A_{i+1}$ mà nó bị chứa trong ít nhất $1998$ đoạn thẳng – hình chiếu. Lấy một điểm $P$ bất kì nằm trong đoạn thẳng $A_i A_{i+1}$ ($P \not\equiv A_i, P \not\equiv A_{i+1}$), qua $P$ dựng đường thẳng $d \perp AB$ thì hiển nhiên $d \parallel MN$ và $d$ cắt ít nhất $1998$ hình tròn nhỏ (đpcm).

**Nhận xét.**
1. "Chìa khóa" để giải quyết bài đã ra là kết quả sau:
   > **Mệnh đề:** Nếu bên trong đoạn thẳng $AB$ độ dài $a$ ta đặt một số hữu hạn đoạn thẳng có tổng độ dài bằng $l$ mà $\dfrac{l}{a} \notin \mathbb{Z}$ thì sẽ tồn tại ít nhất $\left[\dfrac{l}{a}\right] + 1$ đoạn thẳng có điểm chung trong.
   Hầu hết các bạn gửi lời giải tới đã cho lời giải không hoàn chỉnh do đã hoặc không chứng minh, hoặc chứng minh sai, hoặc chứng minh quá vắn tắt kết quả nêu trên.
2. Có 2 bạn cho lời giải sai do đã đưa ra những khẳng định không đúng về hệ thống các đường tròn nhỏ (ví dụ cho rằng phải có $1997$ đường tròn nhỏ đường kính $2$ và một đường tròn nhỏ đường kính $1$, hoặc cho rằng tâm của $(\mathcal{C})$ phải nằm trong mỗi đường tròn nhỏ).
3. Chỉ có 3 bạn cho lời giải hoàn chỉnh: Hà Minh Ngọc (11CT PTTH Lương Thế Vinh, Biên Hòa, Đồng Nai); Nguyễn Hoàng Thạch (9C THCS Ngọc Lâm, Gia Lâm, Hà Nội); Nguyễn Phong Thiên (10 Toán – khối PTCT-Tin – ĐHKHTN – ĐHQG Hà Nội).

*NGUYỄN KHẮC MINH*

## Bài T10/251

**Đề bài:** Gọi $G_i$ là trọng tâm mặt đối diện đỉnh $A_i$ của tứ diện $A_1 A_2 A_3 A_4$ ($i = \overline{1, 4}$). Chứng minh rằng: nếu các đường thẳng qua $G_i$ và vuông góc với mặt chứa $G_i$ của tứ diện $A_1 A_2 A_3 A_4$ đồng quy thì tứ diện $A_1 A_2 A_3 A_4$ là tứ diện trực tâm.

**Lời giải.**

*Cách 1.* *(của bạn Lê Ngọc Cương, 12A PTTH chuyên Gia Lai)*

Gọi $d_i$ ($i = \overline{1, 4}$) là đường thẳng qua $G_i$, vuông góc với mặt chứa $G_i$ của tứ diện $A_1 A_2 A_3 A_4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-t10-251.svg' | relative_url }}" alt="Tứ diện A1A2A3A4 với trọng tâm G và trọng tâm mặt G1">
  <figcaption>Hình vẽ bài T10/251</figcaption>
</figure>

Gọi $G$ là trọng tâm của tứ diện $A_1 A_2 A_3 A_4$. Dễ thấy phép vị tự $V_G^{-3}(G_i) = A_i$ ($i = \overline{1, 4}$) $\Rightarrow (A_2 A_3 A_4) \parallel (G_2 G_3 G_4)$.

Theo giả thiết: $d_1 \perp (A_2 A_3 A_4)$. Vậy $d_1 \perp (G_2 G_3 G_4)$.

Tương tự như vậy ta có: $d_2 \perp (G_3 G_4 G_1)$; $d_3 \perp (G_4 G_1 G_2)$; $d_4 \perp (G_1 G_2 G_3)$.

Suy ra $G_1 G_2 G_3 G_4$ là tứ diện trực tâm $\Rightarrow A_1 A_2 A_3 A_4$ cũng là tứ diện trực tâm (vì $V_G^{-3}(G_1 G_2 G_3 G_4) = A_1 A_2 A_3 A_4$).

*Cách 2.* *(của bạn Nguyễn Đức Thọ, PTTH Lào Cai)*

Gọi $I$ là điểm đồng quy của bốn đường thẳng nói trong đề bài. Ta có:
$$\overrightarrow{G_1 G_2} = \overrightarrow{IG_2} - \overrightarrow{IG_1} = \frac{1}{3}(\overrightarrow{IA_3} + \overrightarrow{IA_4} + \overrightarrow{IA_1}) - \frac{1}{3}(\overrightarrow{IA_2} + \overrightarrow{IA_3} + \overrightarrow{IA_4}) = \frac{1}{3}(\overrightarrow{IA_1} - \overrightarrow{IA_2}) = \frac{1}{3}\overrightarrow{A_2 A_1} \quad (1)$$

Theo giả thiết:
$$\begin{cases} IG_1 \perp (A_2 A_3 A_4) \\ IG_2 \perp (A_3 A_4 A_1) \end{cases} \Rightarrow \begin{cases} \overrightarrow{IG_1} \cdot \overrightarrow{A_3 A_4} = 0 \\ \overrightarrow{IG_2} \cdot \overrightarrow{A_3 A_4} = 0 \end{cases} \Rightarrow (\overrightarrow{IG_2} - \overrightarrow{IG_1}) \cdot \overrightarrow{A_3 A_4} = 0 \Rightarrow \overrightarrow{G_1 G_2} \cdot \overrightarrow{A_3 A_4} = 0 \quad (2)$$

Từ (1), (2) suy ra $\overrightarrow{A_1 A_2} \cdot \overrightarrow{A_3 A_4} = 0 \Rightarrow A_1 A_2 \perp A_3 A_4$.

Tương tự như vậy ta có $A_1 A_3 \perp A_4 A_2$; $A_1 A_4 \perp A_2 A_3$. Vậy $A_1 A_2 A_3 A_4$ là tứ diện trực tâm.

**Nhận xét.** Có 97 bạn giải bài này, hầu hết đều giải đúng. Hoan nghênh hai bạn lớp 8 (Phạm Gia Vĩnh Anh, Vũ Hoàng Hiệp – Hải Phòng) và bạn đọc Nguyễn Văn Thích (44 tuổi, Vĩnh Phúc) cũng tham gia giải. Các bạn có lời giải tốt tiêu biểu: Tô Minh Hoàng (Hải Dương), Trần Nam Dũng (Nghệ An), Nguyễn Văn Thường (Hải Phòng), Nguyễn Tấn Phong (Đà Nẵng), Bùi Thu Cúc, Nguyễn Minh Công, Nguyễn Phong Thiên (Hà Nội), Phạm Hoàng Hà (Vĩnh Phúc), Hoàng Minh Hiếu (Thái Bình), Nguyễn Sơn Hà (Ninh Bình).

*NGUYỄN MINH HÀ*

## Bài L1/251

**Đề bài:** Một vật nặng $m = 1\,\text{kg}$ được treo bằng một sợi dây không giãn $l = 1\,\text{m}$. Ở vị trí cân bằng vật nhận vận tốc ban đầu $v$ theo phương ngang rồi chuyển động theo quỹ đạo tròn vượt qua điểm treo một góc $\alpha = 30^\circ$ so với phương ngang thì bắt đầu rời khỏi quỹ đạo tròn.

1. Tính vận tốc $v$ và vận tốc khi vật bắt đầu rời khỏi cung tròn;
2. Lập phương trình quỹ đạo của vật sau khi rời khỏi cung tròn;
3. Suy luận cho quá trình tiếp theo. Bỏ qua ma sát trong quá trình chuyển động.

**Hướng dẫn giải.**

1. Tại $I$, vật bắt đầu rời khỏi quỹ đạo tròn ($T = 0$):
   $$\frac{mv_0^2}{l} = mg\cos(90^\circ - \alpha) \Rightarrow v_0 = \sqrt{5}\,\text{m/s} \quad (\text{lấy } g = 10\,\text{m/s}^2).$$
   Áp dụng định luật bảo toàn cơ năng (xét vị trí $M$ và $I$):
   $$\frac{mv_0^2}{2} + mgh = \frac{mv^2}{2}, \quad \text{với } h = \frac{3l}{2}.$$
   Suy ra $v = \sqrt{35}\,\text{m/s}$.

2. Chọn hệ trục tọa độ như trên hình vẽ (gốc $O$), tìm được:
   $$x = -\frac{\sqrt{3}}{2} + \frac{\sqrt{5}}{2} t; \quad y = \frac{1}{2} + \frac{\sqrt{15}}{2} t - 5t^2.$$
   Suy ra phương trình quỹ đạo:
   $$y = -4x^2 - 3\sqrt{3}x - 1 \quad (1)$$
   (quỹ đạo là đường parabol).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-l1-251.svg' | relative_url }}" alt="Quỹ đạo tròn và parabol của vật nặng trong bài L1/251">
  <figcaption>Hình vẽ bài L1/251</figcaption>
</figure>

3. Từ (1) nhận xét rằng khi $x = 0, y = -1$, nghĩa là quỹ đạo đi qua điểm $M$: vật trở về vị trí cân bằng ban đầu. Hơn nữa khi đó (áp dụng định luật bảo toàn cơ năng) vật có vận tốc có độ lớn bằng $v$ và có chiều hướng theo phương ngang bên phải (ngược hướng $\vec{v}$ ban đầu). Và lập luận tương tự như trên, ta thấy: vật chuyển động theo cung tròn (bên phải) và bắt đầu rời quỹ đạo tròn tại $I'$ (đối xứng với $I$ qua $Oy$), sau đó vạch quỹ đạo parabol (đối xứng với parabol đầu qua $Oy$), rồi lại trở về $M$. Và sau đó quá trình lặp lại (xem hình vẽ).

*(Lưu ý rằng trị số của khối lượng $m$ không ảnh hưởng đến kết quả của bài toán).*

**Nhận xét.** Các em có lời giải đúng: Nguyễn Anh Tuấn (11A1 PTTH Lê Quý Đôn, Long An); Chu Mạnh Hùng (12A PTTH Nghĩa Đàn, Nghệ An).

*MAI ANH*

## Bài L2/251

**Đề bài:** Cho một đoạn mạch xoay chiều như hình vẽ $R_1 = R_2 = 100\sqrt{3}\,\Omega$; $L = \dfrac{1}{\pi}\,\text{H}$; $C = \dfrac{10^{-4}}{\pi}\,\text{F}$; $u_{AB} = 100\sqrt{2}\sin 100\pi t$ (von). Điện trở ampe kế vô cùng nhỏ. Tính số chỉ ampe kế.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-l2-251-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều bài L2/251">
  <figcaption>Sơ đồ mạch điện bài L2/251</figcaption>
</figure>

**Hướng dẫn giải.** Dùng phương pháp giản đồ vectơ (xem hình).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-02-l2-251-vecto.svg' | relative_url }}" alt="Giản đồ vectơ bài L2/251">
  <figcaption>Giản đồ vectơ bài L2/251</figcaption>
</figure>

Ta có:
$$Z_L = 100\,\Omega; \quad Z_C = 100\,\Omega; \quad \operatorname{tg}\varphi_1 = \frac{R_1}{Z_L} = \sqrt{3} \Rightarrow \varphi_1 = \frac{\pi}{3}; \quad \operatorname{tg}\varphi_2 = \frac{R_2}{Z_C} = \sqrt{3} \Rightarrow \varphi_2 = \frac{\pi}{3}.$$

Từ $I^2 = I_L^2 + I_{R_1}^2$, suy ra:
$$\frac{1}{Z_1^2} = \frac{1}{Z_L^2} + \frac{1}{R_1^2} \Rightarrow Z_1 = 50\sqrt{3}\,\Omega; \quad \text{tương tự } Z_2 = 50\sqrt{3}\,\Omega.$$

Suy ra $U_1 = U_2 = U = 100\,\text{V}$.

$$I_{R_1} = \frac{U_1}{R_1} = \frac{\sqrt{3}}{3}\,\text{A}; \quad I_C = 1\,\text{A}.$$

Số chỉ ampe kế: $\overrightarrow{I_A} = \overrightarrow{I_{R_1}} - \overrightarrow{I_C}$
$$\Rightarrow I_A^2 = I_{R_1}^2 + I_C^2 - 2 I_{R_1} I_C \cos 30^\circ \Rightarrow I_A = \frac{1}{\sqrt{3}}\,\text{A}.$$

**Nhận xét.** Các em có lời giải đúng tiêu biểu: Trương Quang Tri (Quảng Ngãi), Lưu Văn Mạnh (Thanh Hóa), Nguyễn Văn Sinh (Nam Định), Phạm Văn Tập (Hải Phòng), Lê Thanh Bình (Ninh Bình), Lương Minh Đức (Nghệ An), Lê Công Trung (Phú Thọ), Đỗ Hải Đăng (Hà Tây), Nguyễn Trung Kiên, Lê Đức Dũng (Quảng Bình), Vũ Như Phương (Quảng Trị), Đặng Trần Trí (TP Hồ Chí Minh), Nguyễn Anh Tuấn (Long An), Nguyễn Văn Hòa (Bình Thuận), Đào Quý Phúc (Bạc Liêu), Nguyễn Chi Mai (Hà Nội), Nguyễn Phúc Hải (Quảng Ninh), Đàm Hữu Thu (Phú Yên).

*MAI ANH*
