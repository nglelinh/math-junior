---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 330)"
slug: "11-giai-bai-ky-truoc-330"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 334
month: "04"
year: 2005
magazine_pages: "16–25"
pages: "16–25"
lang: vi
permalink: /thtt/334/11-giai-bai-ky-truoc-330/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/330 (Lớp 6)

*Tìm các số nguyên $x, y, z$ thỏa mãn các đẳng thức $\frac{x}{y} + \frac{y}{z} + \frac{z}{x} = \frac{y}{x} + \frac{z}{y} + \frac{x}{z} = x + y + z = 3$.*

**Lời giải.** Điều kiện $x, y, z \ne 0$. Cộng từng vế hai tổng phân thức với $3 = \frac{y}{y} + \frac{z}{z} + \frac{x}{x}$ ta được:

$$\frac{x+y+z}{y} + \frac{x+y+z}{z} + \frac{x+y+z}{x} = 9 \implies \frac{1}{y} + \frac{1}{z} + \frac{1}{x} = 3 \qquad (1).$$

Vì $x, y, z \in \mathbb{Z}\setminus\{0\}$ nên $\frac{1}{x} \le 1$, $\frac{1}{y} \le 1$, $\frac{1}{z} \le 1$ (đẳng thức khi và chỉ khi bằng $1$). Do đó $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \le 3$ (2). Từ (1) và (2) suy ra $x = y = z = 1$.

*Nhận xét:* Cũng có thể giải mà không cần giả thiết $x, y, z$ nguyên bằng cách biến đổi $\frac{x}{y}+\frac{y}{z}+\frac{z}{x} = \frac{y}{x}+\frac{z}{y}+\frac{x}{z} \Leftrightarrow (x-y)(y-z)(z-x) = 0$. *(Biểu dương các bạn ở Hà Nội, Vĩnh Phúc, Nghệ An, Yên Bái, Phú Thọ, Lâm Đồng, Bắc Giang, Hà Tây, Khánh Hòa, Thanh Hóa, Nam Định.)* — *Nguyễn Anh Dũng*

## Bài T2/330 (Lớp 7)

*Tam giác $ABC$ có $\widehat{ACB} = 50^\circ$, $\widehat{BAC} = 100^\circ$. Trên cạnh $AB$ lấy điểm $M$ sao cho $AM = AC$. Hãy so sánh $CM$ và $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/giai-t2-330.svg' | relative_url }}" alt="Hình vẽ giải bài T2/330">
  <figcaption>Hình vẽ bài T2/330</figcaption>
</figure>

**Lời giải.** *(Của bạn Trần Thị Ánh Nguyên, lớp 6/7, THCS Cam Nghĩa, Cam Ranh, Khánh Hòa)*

Kẻ đường cao $AH$ của $\triangle ABC$ và đường cao $AK$ của tam giác cân $AMC$.
- $\triangle ABH$ vuông có $\widehat{B} = 30^\circ$ nên $AH = \frac{1}{2}AB$ (1).
- $\triangle AMC$ cân tại $A$ nên $AK$ là đường phân giác và đường trung tuyến, do đó $\widehat{CAK} = 50^\circ$, $CK = \frac{1}{2}CM$ (2).
- Hai tam giác vuông $AHC$ và $CKA$ có $AC$ chung và $\widehat{ACH} = \widehat{CAK} = 50^\circ$, nên $\triangle AHC = \triangle CKA \Rightarrow AH = CK$ (3).

Từ (1), (2), (3) suy ra $AB = CM$.

*Nhận xét:* Hầu hết các bạn khác dựng tam giác đều $ABD$ về cùng phía với $C$ bờ $AB$ rồi chứng minh $\triangle AMC = \triangle CAD$. *(Biểu dương các bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Quảng Ngãi, Phú Yên, Lâm Đồng, Tiền Giang.)* — *Nguyễn Xuân Bình*

## Bài T3/330

*Tìm tất cả nghiệm nguyên dương của phương trình $x^y + y^z + z^x = 2(x + y + z)$ (1).*

**Lời giải.** Xét hai trường hợp:
- **a)** Nếu $x, y, z \ge 2$ thì $x^y + y^z + z^x \ge x^2 + y^2 + z^2 \ge 2x + 2y + 2z = 2(x+y+z)$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 2$.
- **b)** Tồn tại ít nhất một số bằng $1$, giả sử $z = 1$ (hoán vị vòng quanh cho các nghiệm còn lại). Khi đó (1) trở thành $x^y = 2x + y + 1$ (2).
  - Nếu có ít nhất một số nhỏ hơn $4$: thử $y = 2 \Rightarrow x = 3$; $x = 3 \Rightarrow y = 2$; $y = 3 \Rightarrow x = 2$; $x = 2 \Rightarrow y = 3$.
  - Nếu $x \ge 4$ và $y \ge 4$: từ $(x-4)(y-4) \ge 0 \Rightarrow xy \ge 2x + 2y + 2(x+y-8) > 2x + y + 1$ (3). Mặt khác quy nạp theo $y \ge 4$ ta có $x^y > xy$ (với $y=4$: $x^4 > 4x$; bước quy nạp $x^{k+1} = x\cdot x^k > x\cdot xk \ge x\cdot 4k > x(k+1)$). Vậy $x^y > 2x + y + 1$, vô nghiệm.

Tóm lại (1) có các nghiệm $(x, y, z)$ là $(2,2,2)$ và các hoán vị của $(1,2,3)$: $(1,2,3), (1,3,2), (2,1,3), (2,3,1), (3,1,2), (3,2,1)$.

*Nhận xét:* Lưu ý vai trò $x, y, z$ chỉ là hoán vị vòng quanh, không bình đẳng để giả sử $x \ge y \ge z$. *(Biểu dương các bạn ở Phú Thọ, Hà Nội, Bắc Ninh, Hưng Yên, Nam Định, Thanh Hóa, Thừa Thiên – Huế, Quảng Nam, Khánh Hòa.)* — *Việt Hải*

## Bài T4/330

*Giải phương trình $\sqrt{\sqrt{3} - x} = x\sqrt{\sqrt{3} + x}$.*

**Lời giải.** *(Của bạn Nguyễn Tiến Thanh, 9C, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ)*

Điều kiện: $0 \le x \le \sqrt{3}$. Bình phương hai vế được:

$$\sqrt{3} - x = x^2(\sqrt{3} + x) \Leftrightarrow x^3 + \sqrt{3}x^2 + x - \sqrt{3} = 0$$

$$\Leftrightarrow \left(x + \frac{1}{\sqrt{3}}\right)^3 = \sqrt{3} + \left(\frac{1}{\sqrt{3}}\right)^3 = \frac{10}{3\sqrt{3}} \Leftrightarrow x = \frac{\sqrt[3]{10} - 1}{\sqrt{3}} \quad \text{(thỏa mãn ĐK)}.$$

*Nhận xét:* Cách giải trên mở rộng cho phương trình $\sqrt{bx+c} = x\sqrt{px+q}$ với $q^2 = -3pb$. *(Biểu dương các bạn ở Phú Thọ, Bắc Ninh, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Bạc Liêu, Hà Nội.)* — *Trần Hữu Nam*

## Bài T5/330

*Chứng minh bất đẳng thức $\frac{a^3+b^3+c^3}{2abc} + \frac{a^2+b^2}{c^2+ab} + \frac{b^2+c^2}{a^2+bc} + \frac{c^2+a^2}{b^2+ac} \ge \frac{9}{2}$ với $a, b, c > 0$.*

**Lời giải.** *(Của Ngô Sơn Tùng, 9A3, THCS Nguyễn Đăng Đạo, TX Bắc Ninh, Bắc Ninh)*

Gọi vế trái là $A$, ta viết:

$$A = \left(\frac{a^2+bc}{2bc} + \frac{b^2+c^2}{a^2+bc}\right) + \left(\frac{b^2+ac}{2ac} + \frac{c^2+a^2}{b^2+ac}\right) + \left(\frac{c^2+ab}{2ab} + \frac{a^2+b^2}{c^2+ab}\right) - \frac{3}{2}.$$

Áp dụng $X^2 + Y^2 \ge 2XY$ rồi BĐT Cô-si cho từng ngoặc:

$$A \ge \left(\frac{a^2+bc}{2bc} + \frac{2bc}{a^2+bc}\right) + \left(\frac{b^2+ac}{2ac} + \frac{2ac}{b^2+ac}\right) + \left(\frac{c^2+ab}{2ab} + \frac{2ab}{c^2+ab}\right) - \frac{3}{2} \ge 2 + 2 + 2 - \frac{3}{2} = \frac{9}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*(Tòa soạn nhận được 160 bài giải đúng; biểu dương các bạn ở An Giang, Hải Phòng, Quảng Ngãi, Thừa Thiên – Huế, Hà Nội, Bạc Liêu, Yên Bái, Phú Thọ, Vĩnh Phúc, Thái Bình, Bà Rịa – Vũng Tàu, Hà Tây, TP. Hồ Chí Minh, Nam Định, Hải Dương, Quảng Trị, Thanh Hóa, Đắk Lắk, Hà Tĩnh, Nghệ An.)* — *Phan Doãn Thoại*

## Bài T6/330

*Cho tam giác $ABC$ có $AB = AC$. Từ điểm $M$ trên $BC$ kẻ $MP \perp AB$ và $MQ \perp AC$ ($P \in AB, Q \in AC$). Chứng minh rằng đường trung trực của $PQ$ luôn đi qua một điểm cố định khi $M$ di động trên cạnh $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/giai-t6-330.svg' | relative_url }}" alt="Hình 1 và Hình 2 giải bài T6/330">
  <figcaption>Hình 1 và Hình 2 — Bài T6/330</figcaption>
</figure>

**Lời giải.** Vẽ $AH \perp BC$ thì $H$ là trung điểm $BC$ và $AH$ là phân giác $\widehat{BAC}$. Ba điểm $H, P, Q$ cùng nằm trên đường tròn đường kính $AM$.
- Nếu $Q$ nằm trong đoạn $AC$ (h. 1): $\widehat{BAH} = \widehat{HAP}, \widehat{CAH} = \widehat{HAQ}$. Do $APHQ$ nội tiếp nên $\widehat{HAP} = \widehat{HQP}$ và $\widehat{HAQ} = \widehat{HPQ}$. Kết hợp $\widehat{BAH} = \widehat{CAH}$ suy ra $\widehat{HPQ} = \widehat{HQP} \Rightarrow HP = HQ$.
- Nếu $Q$ nằm ngoài đoạn $AC$ (h. 2) hoặc $P$ ngoài đoạn $AB$: tương tự nhờ góc bù $\widehat{CAH} + \widehat{HAQ} = 180^\circ$ và $\widehat{HAQ} + \widehat{HPQ} = 180^\circ$.
- Khi $M \equiv B$ hoặc $M \equiv C$, kết quả hiển nhiên.

Vậy đường trung trực của $PQ$ luôn đi qua điểm cố định $H$ (chân đường cao từ $A$). *(Biểu dương các bạn ở Phú Thọ, Hà Nội, Nam Định, Thanh Hóa, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi, Khánh Hòa.)* — *Vũ Kim Thủy*

## Bài T7/330

*Cho tam giác $ABC$ với đường cao $AH$ ($H$ khác $B, C$). Kẻ $HE \parallel AC$ và $HM \perp AB$ ($E, M \in AB$). Kẻ $HF \parallel AB$ và $HN \perp AC$ ($F, N \in AC$). Chứng minh rằng ba đường thẳng $EF, MN$ và $BC$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/giai-t7-330.svg' | relative_url }}" alt="Hình vẽ giải bài T7/330">
  <figcaption>Hình vẽ bài T7/330</figcaption>
</figure>

**Lời giải.** *(Dựa theo Vũ Duy Thành, 9C, THCS Đào Sư Tích, Trực Ninh, Nam Định)*

Xét $H \in BC$ (trường hợp ngoài tương tự; cần thêm giả thiết $\triangle ABC$ không cân tại $A$ để tồn tại giao điểm). Gọi $I = EF \cap BC$, theo định lí Ta-lét trong $\triangle IFC$ có $EH \parallel FC$:

$$\frac{IH}{IC} = \frac{HE}{CF} \qquad (1).$$

Gọi $I' = MN \cap BC$, $P = FH \cap MN$. Ta có $\widehat{FHC} = \widehat{ABH} = \widehat{MHA} = \widehat{MNA}$ nên 4 điểm $H, P, N, C$ đồng viên. Vì $\widehat{HNC} = 90^\circ$ nên $\widehat{HPC} = 90^\circ \Rightarrow CP \perp HF \Rightarrow CP \parallel MH$ (vì $MH \perp AB, HF \parallel AB$). Do đó:

$$\frac{I'H}{I'C} = \frac{MH}{CP} \qquad (2).$$

Lại có $\triangle EMH \sim \triangle FPC$ nên $\frac{MH}{CP} = \frac{HE}{CF}$ (3). Từ (1), (2), (3) suy ra $\frac{IH}{IC} = \frac{I'H}{I'C} \Rightarrow I \equiv I'$. Vậy $EF, MN, BC$ đồng quy. *(Biểu dương các bạn ở Hà Nội, Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Tây, Thanh Hóa, Nghệ An, Hà Tĩnh, Đà Nẵng, Bạc Liêu, TP. Hồ Chí Minh.)* — *Hồ Quang Vinh*

## Bài T8/330

*Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $P = x^{y^z}$ trong đó $x, y, z$ là các số nguyên lớn hơn $2$ và thỏa mãn $x + y + z = 20$.*

**Lời giải.** *(Dựa trên ý của bạn Trịnh Ngọc Tú, 10 Toán, THPT Nguyễn Huệ, Hà Tây và bạn Bùi Khắc Kiên, 11, THPT Lam Sơn, Thanh Hóa)*

**a) Tìm giá trị nhỏ nhất:** Ta chứng minh $x^{y^z} \ge 14^{3^3} \Leftrightarrow y^z \ln x \ge 27\ln 14$.
- Nếu $y \ge 5$: $y^z \ln x \ge 5^3 \ln 3 > 125 > 27\ln 14$.
- Nếu $y = 4, z \ge 4$: $y^z \ln x \ge 4^4 \ln 3 > 256 > 27\ln 14$.
- Nếu $y = 4, z = 3$ thì $x = 13$: $4^3 \ln 13 = 64\ln 13 > 27\ln 14$.
- Nếu $y = 3, z \ge 4$: $3^z \ln x \ge 81\ln 3 > 27\ln 14$.

Vậy $P_{\min} = 14^{3^3}$ (khi $x = 14, y = 3, z = 3$).

**b) Tìm giá trị lớn nhất:** Nhận xét $y^z \ln x \le y^{17-y}\ln 3$. Thật vậy, với $x = 3$ có dấu bằng; với $x \ge 4$ thì $y^z \ln x \le y^{16-y}\ln x = y^{17-y}\ln 3 \cdot \frac{\ln x}{y\ln 3} < y^{17-y}\ln 3$ (vì $\frac{\ln x}{y\ln 3} \le \frac{\ln 14}{3\ln 3} < 1$). Vậy $P \le 3^{y^{17-y}}$.

Xét $g(y) = \ln(y^{17-y}) = (17-y)\ln y$ trên $[3; 14]$ có $g'(y) = \frac{17 - y - y\ln y}{y}$, nên $g'(y) > 0$ với $y \le 6$ và $g'(y) < 0$ với $y \ge 7$. So sánh $g(6) > g(7)$, ta được $P_{\max} = 3^{6^{11}}$ (khi $x = 3, y = 6, z = 11$). *(Biểu dương các bạn ở Nam Định, Phú Thọ, Hải Dương, Thanh Hóa, Đồng Nai, Vĩnh Phúc, Bắc Giang, Hòa Bình.)* — *Đặng Hùng Thắng*

## Bài T9/330

*Gọi $M$ và $m$ là giá trị lớn nhất và nhỏ nhất của hàm số $f(x) = \cos(2002x) + k\cos(x+\alpha)$ ($k, \alpha \in \mathbb{R}$). Chứng minh rằng $M^2 + m^2 \ge 2$.*

**Lời giải.** Ta có $f(0) = 1 + k\cos\alpha \le M$ và $f(\pi) = 1 - k\cos\alpha \le M$. Cộng lại được $2 \le 2M \Rightarrow M \ge 1 \Rightarrow M^2 \ge 1$ (1).

Tương tự $f\left(\frac{\pi}{2}\right) = -1 - k\sin\alpha \ge m$ và $f\left(-\frac{\pi}{2}\right) = -1 + k\sin\alpha \ge m$. Cộng lại được $-2 \ge 2m \Rightarrow m \le -1 \Rightarrow m^2 \ge 1$ (2). Từ (1) và (2) suy ra $M^2 + m^2 \ge 2$.

*Nhận xét:* Mở rộng cho $f(x) = \beta\cos(2(2n+1)x) + k\cos(x+\alpha)$ ($\beta > 0$) ta có $M^2 + m^2 \ge 2\beta^2$. *(Biểu dương đông đảo các bạn lớp 10 ở Bắc Giang, Bắc Ninh, Bình Định, Đắk Lắk, Đà Nẵng, Hải Dương, Hà Nam, Hà Nội, Hà Tây, Hà Tĩnh, Nghệ An, Thanh Hóa, Phú Thọ, Quảng Bình, Quảng Ngãi, Vĩnh Phúc.)* — *Nguyễn Văn Mậu*

## Bài T10/330

*Cho số nguyên dương $n$. Xét hàm số $f: [0; n] \to \mathbb{R}$ liên tục thỏa mãn $f(0) = f(n)$. Chứng minh rằng tồn tại $n$ cặp số $(a_i, b_i)$ ($i = 1, \dots, n$) thuộc $[0; n]$ sao cho $b_i - a_i \in \mathbb{N}^*$ và $f(a_i) = f(b_i)$ với mọi $i = 1, \dots, n$ (các cặp đôi một khác nhau).*

**Lời giải.** Quy nạp theo $n$. Với $n = 1$, chọn $a_1 = 0, b_1 = 1$.

Giả sử đúng với $n = k$, xét $n = k + 1$ với $f(0) = f(k+1)$. Đặt $g(x) = f(x+1) - f(x)$ liên tục trên $[0; k]$. Ta có $g(0) + g(1) + \dots + g(k) = f(k+1) - f(0) = 0$, nên tồn tại $i, j \in \{0, 1, \dots, k\}$ sao cho $g(i)g(j) \le 0$. Theo định lí Bolzano–Cauchy tồn tại $\bar{x} \in [0; k]$ sao cho $g(\bar{x}) = 0$, tức $f(\bar{x}+1) = f(\bar{x})$. Chọn cặp đầu tiên $(a_1, b_1) = (\bar{x}, \bar{x}+1)$.

Xét hàm $h: [0; k] \to \mathbb{R}$ xác định bởi $h(x) = f(x)$ nếu $0 \le x \le \bar{x}$ và $h(x) = f(x+1)$ nếu $\bar{x} < x \le k$. Khi đó $h$ liên tục và $h(0) = h(k)$. Theo giả thiết quy nạp, tồn tại $k$ cặp $(c_i, d_i)$ trên $[0; k]$ với $d_i - c_i \in \mathbb{N}^*$ và $h(c_i) = h(d_i)$. Đặt $a_{i+1} = c_i$ (nếu $c_i \le \bar{x}$) hoặc $c_i + 1$ (nếu $c_i > \bar{x}$), và tương tự cho $b_{i+1}$ theo $d_i$ (so với $\bar{x}$), ta thu được đủ $k+1$ cặp thỏa mãn bài toán. — *Nguyễn Minh Đức*

## Bài T11/330

*Trong mặt phẳng cho đường thẳng $xy$ và đoạn thẳng $AB \perp xy$ tại $A$. Trên tia $Ax$ lấy $C$, trên tia $Ay$ lấy $D$ ($C, D \ne A$). Kẻ $AE \perp BC$ ($E \in BC$) và $AF \perp BD$ ($F \in BD$). Một đường thẳng qua trung điểm $Q$ của $AB$ cắt $xy, BC, BD$ ở $P, M, N$. Chứng minh rằng $P, E, F$ thẳng hàng khi và chỉ khi $Q$ là trung điểm của $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/giai-t11-330.svg' | relative_url }}" alt="Hình vẽ giải bài T11/330">
  <figcaption>Hình vẽ bài T11/330</figcaption>
</figure>

**Lời giải.** Sử dụng bổ đề tỉ số kép: với hai đường thẳng $\Delta, \Delta'$ cắt nhau tại $O$, các đường thẳng $AA', BB', CC'$ đồng quy hoặc đôi một song song khi và chỉ khi $(OABC) = (OA'B'C')$.

- **Điều kiện đủ:** Nếu $Q$ là trung điểm của $AB$ và $MN$ thì $AMBN$ là hình bình hành. Theo Ta-lét và hệ thức lượng trong tam giác vuông:

$$\frac{\overline{MB}}{\overline{MC}} : \frac{\overline{EB}}{\overline{EC}} = \frac{\overline{AD}}{\overline{AC}} : \frac{\overline{AB}^2}{\overline{AC}^2} = \frac{\overline{AD}\cdot\overline{AC}}{\overline{AB}^2}, \qquad \frac{\overline{NB}}{\overline{ND}} : \frac{\overline{FB}}{\overline{FD}} = \frac{\overline{AC}\cdot\overline{AD}}{\overline{AB}^2}.$$

Suy ra $(BCME) = (BDNF)$. Vì $P = MN \cap CD$, theo bổ đề trên ta có $P, E, F$ thẳng hàng.
- **Điều kiện cần:** Trên $BC, BD$ lấy $M', N'$ sao cho $BM'AN'$ là hình bình hành thì $Q$ là trung điểm $M'N'$. Gọi $P' = M'N' \cap xy$, theo chiều đủ $P', E, F$ thẳng hàng nên $P' \equiv P \Rightarrow M'N' \equiv MN \Rightarrow M' \equiv M, N' \equiv N$, suy ra $Q$ là trung điểm $MN$. *(Biểu dương các bạn ở Thanh Hóa, Hải Dương, Đồng Nai, Nghệ An, Quảng Nam, Hà Nội.)* — *Nguyễn Minh Hà*

## Bài T12/330

*Cho tứ diện đều $A_1 A_2 A_3 A_4$. Gọi $d_i$ ($i=1,2,3,4$) là khoảng cách từ điểm $M$ bất kì trong không gian tới mặt đối diện đỉnh $A_i$, và $x_i = MA_i$. Chứng minh $x_1^2 + x_2^2 + x_3^2 + x_4^2 \le 9(d_1^2 + d_2^2 + d_3^2 + d_4^2)$ $(*)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/giai-t12-330.svg' | relative_url }}" alt="Hình vẽ giải bài T12/330">
  <figcaption>Hình vẽ bài T12/330 — Tứ diện đều nội tiếp hình lập phương</figcaption>
</figure>

**Lời giải.** Dựng hình lập phương cạnh $a$ ngoại tiếp tứ diện đều $A_1 A_2 A_3 A_4$ trong hệ trục $Oxyz$ sao cho $A_1(a;0;0)$, $A_2(0;a;0)$, $A_3(0;0;a)$, $A_4(a;a;a)$ và trọng tâm $Q\left(\frac{a}{2};\frac{a}{2};\frac{a}{2}\right)$. Bốn mặt phẳng $(\alpha_i)$ có phương trình:

$$\alpha_1: x-y-z+a=0;\quad \alpha_2: -x+y-z+a=0;\quad \alpha_3: -x-y+z+a=0;\quad \alpha_4: x+y+z-a=0.$$

Với $M(x_0, y_0, z_0)$, ta có $d_1^2 = \frac{1}{3}(x_0-y_0-z_0+a)^2$, $x_1^2 = (x_0-a)^2 + y_0^2 + z_0^2$, tương tự cho $i = 2, 3, 4$. Tính trực tiếp thu được:

$$9\sum_{i=1}^4 d_i^2 - \sum_{i=1}^4 x_i^2 = 8\left[\left(x_0 - \frac{a}{2}\right)^2 + \left(y_0 - \frac{a}{2}\right)^2 + \left(z_0 - \frac{a}{2}\right)^2\right] = 8QM^2 \ge 0.$$

Suy ra $(*)$; đẳng thức xảy ra khi và chỉ khi $M \equiv Q$. *(Biểu dương các bạn ở Thanh Hóa, Hải Dương, Nghệ An, Đà Nẵng, Bà Rịa – Vũng Tàu.)* — *Nguyễn Đăng Phất*

## Bài L1/330 (Vật lí)

*Một buồng thang máy có treo một con lắc lò xo ($k = 49\text{ N/m}$) và một con lắc đơn. Khi thang máy đứng yên, phương trình dao động của chúng là $x = 2\sin(14t - \frac{\pi}{2})\text{ (cm)}$ và $\alpha = 8^\circ\sin(14t + \frac{\pi}{2})$. Khi con lắc đơn qua vị trí cân bằng thì thang máy chuyển động đi lên nhanh dần đều với gia tốc $a = \frac{7}{9}g$. Sau $\frac{3\pi}{4}\text{ s}$ thì dây treo thang máy bị đứt. a) Viết phương trình dao động mới khi dây chưa đứt. b) Mô tả chuyển động kể từ khi dây đứt ($g = 10\text{ m/s}^2$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/giai-l1-l2-330.svg' | relative_url }}" alt="Hình vẽ giải bài L1/330 và L2/330">
  <figcaption>Hình vẽ Bài L1/330 (con lắc trong thang máy) và Bài L2/330 (gương phẳng giao thoa)</figcaption>
</figure>

**Lời giải.**
- **a)** Tại $t_1 = \frac{T}{4} = \frac{\pi}{28}\text{ s}$, cả hai qua VTCB lần đầu ($v_1 = 28\text{ cm/s}$). Trong hệ quy chiếu thang máy, $g' = g + a = \frac{16}{9}g$.
  - *Con lắc đơn:* $\omega_1 = \sqrt{\frac{g'}{l}} = \frac{4}{3}\omega = \frac{56}{3}\text{ rad/s}$. Bảo toàn năng lượng: $mg'l\frac{\alpha_0'^2}{2} = mgl\frac{\alpha_0^2}{2} \Rightarrow \alpha_0' = \frac{3}{4}\alpha_0 = 6^\circ$. Kết hợp pha tại $t_1 = \frac{\pi}{28}$: $\alpha = 6^\circ\sin\left(\frac{56}{3}t - \frac{2\pi}{3}\right)$.
  - *Con lắc lò xo:* Độ dãn mới dịch xuống $OO' = \Delta l_0' - \Delta l_0 = \frac{7}{9}\frac{g}{\omega^2} \approx 4\text{ cm}$. Tại $t_1$, $x_1 = 4\text{ cm}, v_1 = 28\text{ cm/s} \Rightarrow A' = \sqrt{x_1^2 + \frac{v_1^2}{\omega^2}} = 2\sqrt{5}\text{ cm}$, $\sin\varphi = -\frac{1}{\sqrt{5}}$, nên $x = 4 + 2\sqrt{5}\sin(14t + \varphi)\text{ (cm)}$.
- **b)** Khi dây treo thang máy đứt (rơi tự do, không trọng lượng), vật nặng con lắc đơn chuyển động tròn đều với vận tốc $\frac{2\pi}{63}\text{ m/s}$, còn con lắc lò xo dao động điều hòa quanh vị trí không biến dạng $O''$ với $\omega = 14\text{ rad/s}$ và biên độ $2\text{ cm}$. *(Biểu dương bạn Dương Trung Hiếu, Bắc Giang.)* — *Mai Anh*

## Bài L2/330 (Vật lí)

*Khe hẹp $S$ đặt cách gương phẳng $G$ một khoảng $1\text{ mm}$, màn $E$ vuông góc gương cách khe $2\text{ m}$. Trên màn quan sát được khoảng cách giữa 15 vạch sáng liên tiếp là $0{,}84\text{ cm}$ (hai vạch ngoài cùng tại $M, N$). 1) Giải thích hiện tượng. 2) Tính bước sóng $\lambda$. 3) Chiếu đồng thời thêm ánh sáng $\lambda_x$ thấy trên $MN$ có 27 vạch sáng, trong đó 5 vạch trùng nhau (gồm cả $M, N$). Tính $\lambda_x$.*

**Lời giải.**
1. Hiện tượng giao thoa của hai chùm sáng kết hợp (trực tiếp từ $S$ và phản xạ qua gương $G$, tương đương khe I-âng với nguồn ảo $S'$, $a = SS' = 2\text{ mm}$, $D = 2\text{ m}$).
2. Giữa 15 vạch sáng liên tiếp có 14 khoảng vân: $14i = 0{,}84\text{ cm} \Rightarrow i = 0{,}06\text{ cm}$. Suy ra $\lambda = \frac{ai}{D} = 0{,}6\text{ }\mu\text{m}$.
3. Tổng số vân sáng của cả hai hệ trên $MN$ là $27 + 5 = 32$, nên hệ $\lambda_x$ có $32 - 15 = 17$ vân sáng (16 khoảng vân): $16\frac{\lambda_x D}{a} = MN \Rightarrow \lambda_x = \frac{a\cdot MN}{16D} = 0{,}525\text{ }\mu\text{m}$.

*(Biểu dương các bạn ở Bắc Ninh, Bắc Giang, Vĩnh Phúc, Hưng Yên, Đồng Tháp, Quảng Ngãi, Hải Phòng, Hà Tây, Thanh Hóa, Hà Nội, Tiền Giang, Quảng Nam.)* — *Mai Anh*
