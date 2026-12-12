---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 418)"
slug: "10-giai-bai-ky-truoc-418"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 422
month: "08"
year: 2012
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/422/10-giai-bai-ky-truoc-418/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/418

**Đề bài.** *Cho $A = 1^5 + 2^5 + 3^5 + \dots + 2011^5$. Hãy tìm chữ số tận cùng của $A$.*

**Lời giải.**

- Với mọi $a \in \mathbb{N}$, hai số $a^5$ và $a$ có cùng chữ số tận cùng. Thật vậy:

$$a^5 - a = a(a^4 - 1) = a(a^2 - 1)(a^2 + 1) = a(a - 1)(a + 1)(a^2 - 4 + 5) = a(a - 1)(a + 1)(a - 2)(a + 2) + 5a(a - 1)(a + 1).$$

Tích năm số nguyên liên tiếp chia hết cho $5$ và tích hai số nguyên liên tiếp chia hết cho $2$, nên $a^5 - a \;\vdots\; 10$.

- Đặt $B = 1 + 2 + 3 + \dots + 2011$. Ta có $A = (1^5 - 1) + (2^5 - 2) + \dots + (2011^5 - 2011) + B$, do đó $A$ và $B$ có cùng chữ số tận cùng.
- Nhận xét $1 + 9 = 2 + 8 = 3 + 7 = 4 + 6 = 10$ nên tổng 10 số nguyên liên tiếp từ $1$ đến $10$ tận cùng bằng $5$. Suy ra tổng 2000 số nguyên liên tiếp từ $1$ đến $2000$ tận cùng bằng $0$, còn tổng 11 số từ $2001$ đến $2011$ tận cùng bằng $5 + 1 = 6$. Vậy chữ số tận cùng của $B$ (và của $A$) là $6$. $\blacksquare$

*Nhận xét (Việt Hải):* Nhiều học sinh lớp 6 từ Vĩnh Phúc, Thái Nguyên, Thanh Hóa, Nghệ An, Hà Tĩnh gửi lời giải tốt.

## Bài T2/418

**Đề bài.** *Cho tam giác $ABC$ vuông cân tại $A$. Trên nửa mặt phẳng bờ $AB$ chứa $C$ dựng tam giác $ABD$ vuông cân tại $B$. Gọi $E$ là trung điểm của $BD$. Vẽ $CM \perp AE$ tại $M$, gọi $N$ là trung điểm $CM$ và $K$ là giao điểm của $BM$ với $DN$. Tính $\widehat{BKD}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/10-t2-418.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/418">
</figure>

Từ giả thiết suy ra $AB = AC = DB = DC$ và $\widehat{CDB} = \widehat{DCA} = 90^\circ$ (tứ giác $ABDC$ là hình vuông). Vẽ $BH \perp AE$ ($H \in AE$), gọi $P = CM \cap AB$.

Vì $\widehat{A} = \widehat{B} = 90^\circ$, $CA = AB$ và $\widehat{ACP} = \widehat{BAE} = 90^\circ - \widehat{MAC}$ nên $\triangle ABE = \triangle CAP$ (g.c.g) $\Rightarrow AP = BE = \dfrac{1}{2}BD = \dfrac{1}{2}BA$, tức $AP = BP$.

Tam giác $PHA$ cân tại $P$ có $PM \perp HA$ nên $HM = AM$ (1). Mặt khác $\triangle ABH = \triangle CAM$ (cạnh huyền – góc nhọn) $\Rightarrow BH = AM$ (2). Từ (1) và (2) suy ra $HM = HB$, nên $\triangle HBM$ vuông cân tại $H$, dẫn đến $\widehat{BMH} = 45^\circ$.

Lại có $AH = CM \Rightarrow AM = CN \left(= \dfrac{1}{2}CM\right)$, do đó $\triangle CDN = \triangle ACM \Rightarrow \widehat{DNC} = \widehat{CMA} = 90^\circ \Rightarrow DN \perp CP$. Vì $EM \perp CP$ nên $DN \parallel EM$, suy ra $\widehat{BKD} = \widehat{BME} = 45^\circ$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán có nhiều cách giải; nhiều bạn ở Phú Thọ, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, Bình Định, Trà Vinh có lời giải tốt.

## Bài T3/418

**Đề bài.** *Tìm nghiệm nguyên dương của phương trình $3^x - 32 = y^2$ (1).*

**Lời giải.**

- **Trường hợp $x$ lẻ ($x = 2k + 1, k \in \mathbb{N}$):** Phương trình (1) thành $3 \cdot 9^k - 32 = y^2$. Vì $9 \equiv 1 \pmod 8$ nên $3 \cdot 9^k - 32 \equiv 3 \pmod 8$ (2). Trong khi đó $y$ lẻ nên $y^2 \equiv 1 \pmod 8$ (3). Từ (2) và (3) suy ra không có nghiệm.
- **Trường hợp $x$ chẵn ($x = 2k, k \in \mathbb{N}^*$):** Phương trình (1) viết lại thành $(3^k - y)(3^k + y) = 32$ (4). Do $3^k + y > 3^k - y > 0$ và cả hai thừa số đều chẵn, ta chỉ có hai khả năng:
  - $3^k - y = 2,\; 3^k + y = 16 \Leftrightarrow 3^k = 9,\; y = 7 \Leftrightarrow k = 2,\; y = 7 \Rightarrow x = 4,\; y = 7$.
  - $3^k - y = 4,\; 3^k + y = 8 \Leftrightarrow 3^k = 6,\; y = 2$ (vô nghiệm).

Vậy nghiệm nguyên dương duy nhất là $(x; y) = (4; 7)$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Nhiều bạn ở Bắc Ninh, Vĩnh Phúc, Phú Thọ, Nam Định, Nghệ An, Thanh Hóa, Hà Tĩnh, Quảng Ngãi giải ngắn gọn.

## Bài T4/418

**Đề bài.** *Tìm giá trị nhỏ nhất của biểu thức $A = \dfrac{1}{x^3 + xy + y^3} + \dfrac{4x^2 y^2 + 2}{xy}$ với $x, y > 0$ và $x + y = 1$.*

**Lời giải.**

Áp dụng bất đẳng thức phụ quen thuộc $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ với $a, b > 0$ (đẳng thức khi $a = b$) (1).

Do $x + y = 1$ nên $x^3 + y^3 + xy = (x + y)(x^2 - xy + y^2) + xy = x^2 + y^2$, từ đó:

$$A = \frac{1}{x^2 + y^2} + 4xy + \frac{2}{xy} = \left(\frac{1}{x^2 + y^2} + \frac{1}{2xy}\right) + \left(4xy + \frac{1}{4xy}\right) + \frac{5}{4xy}.$$

Ta đánh giá từng hạng tử:

- Theo (1): $\dfrac{1}{x^2 + y^2} + \dfrac{1}{2xy} \ge \dfrac{4}{(x + y)^2} = 4$ (2).
- Theo AM–GM: $4xy + \dfrac{1}{4xy} \ge 2$ (3).
- Do $1 = x + y \ge 2\sqrt{xy} \Rightarrow xy \le \dfrac{1}{4} \Rightarrow \dfrac{5}{4xy} \ge 5$ (4).

Cộng (2), (3), (4) được $A \ge 4 + 2 + 5 = 11$. Dấu bằng xảy ra khi và chỉ khi $x = y = \dfrac{1}{2}$. Vậy $\min A = 11$ tại $x = y = \dfrac{1}{2}$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Kết quả vẫn đúng khi thay giả thiết $x + y = 1$ bởi $x + y \le 1$. Đông đảo học sinh trên cả nước giải đúng.

## Bài T5/418

**Đề bài.** *Cho tam giác nhọn $ABC$ với trực tâm $H$. Chứng minh $ABC$ là tam giác đều khi và chỉ khi $\dfrac{AH}{BC} = \dfrac{BH}{CA} = \dfrac{CH}{AB}$.*

**Lời giải** *(theo bạn Trần Tùng Lâm, 9A2, THCS Trần Phú, TP. Phủ Lý, Hà Nam).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/10-t5-418.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/418">
</figure>

Kẻ ba đường cao $AD, BE, CF$. Khi đó $\widehat{HAE} = \widehat{CBE} = 90^\circ - \widehat{ACB}$ và $\widehat{AEH} = \widehat{BEC} = 90^\circ$, nên $\triangle AEH \sim \triangle BEC$ (g.g) $\Rightarrow \dfrac{AH}{BC} = \dfrac{AE}{BE} = \cot A$.

Tương tự $\dfrac{BH}{CA} = \cot B$ và $\dfrac{CH}{AB} = \cot C$. Do đó tam giác $ABC$ đều khi và chỉ khi $\cot A = \cot B = \cot C \Leftrightarrow \dfrac{AH}{BC} = \dfrac{BH}{CA} = \dfrac{CH}{AB}$. $\blacksquare$

*Nhận xét (Nguyễn Thị Thanh):* Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Nội, Hà Nam, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Đồng Tháp có lời giải ngắn gọn.

## Bài T6/418

**Đề bài.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. Gọi $D$ là tiếp điểm của $(I)$ với $BC$. Đường tròn đường kính $AI$ cắt $(O)$ tại $M \ne A$ và cắt đường thẳng qua $A$ song song $BC$ tại $N$. Chứng minh $MO$ đi qua trung điểm của $DN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/10-t6-418.svg' | relative_url }}" alt="Hình vẽ giải Bài T6/418">
</figure>

Không mất tính tổng quát, giả sử $AC > AB$. Gọi $E, F$ lần lượt là tiếp điểm của $(I)$ với $AB, AC$; đặt $J = NF \cap BC$ và $L = MO \cap DN$.

Bốn điểm $M, N, E, F$ cùng nằm trên đường tròn đường kính $AI$, gọi là $(\mathcal{C}_1)$.

Vì $\widehat{MAC} = \widehat{MAF} = \widehat{MNF} = \widehat{MNJ}$ và $\widehat{MAC} + \widehat{MBC} = 180^\circ$ nên $\widehat{MBC} + \widehat{MNJ} = 180^\circ$, suy ra $B, M, N, J$ đồng viên trên đường tròn $(\mathcal{C}_2)$.

Lại có $\widehat{EBD} = \widehat{EIN} = \widehat{EFN}$, suy ra $B, E, F, J$ đồng viên trên đường tròn $(\mathcal{C}_3)$.

Xét trục đẳng phương của từng cặp trong ba đường tròn $(\mathcal{C}_1), (\mathcal{C}_2), (\mathcal{C}_3)$: $MN$, $EF$, $BC$ đồng quy tại một điểm $T$. Khi đó $TD^2 = \overline{TE}\cdot\overline{TF} = \overline{TM}\cdot\overline{TN}$, suy ra $DM \perp MN$ (do $T, D$ và đường tròn đường kính $DN$... cụ thể từ phương tích kết hợp góc vuông tại $M$ suy ra $\widehat{DMN} = 90^\circ$).

Gọi $(O; R)$ là đường tròn ngoại tiếp $\triangle ABC$, $(L; R')$ là đường tròn đường kính $DN$, và $P, K$ lần lượt là giao điểm thứ hai của các tia $MN, MD$ với $(O)$. Xét phép vị tự $\mathcal{H}\!\left(M; k = \dfrac{R}{R'}\right)$ biến $(L) \mapsto (O)$, $L \mapsto O$, $N \mapsto P$, $D \mapsto K$, suy ra $DN \mapsto KP$. Do $KP$ là đường kính của $(O)$ có trung điểm $O$ nên $L$ là trung điểm của $DN$. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Nhiều học sinh THPT chuyên trên cả nước đưa ra các cách giải hay và ngắn gọn.

## Bài T7/418

**Đề bài.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{xy + (x - y)(\sqrt{xy} - 2)} + \sqrt{x} = y + \sqrt{y} & (1) \\ (x + 1)\big(y + \sqrt{xy} + x(1 - x)\big) = 4 & (2) \end{cases}$$

**Lời giải.**

Điều kiện: $x \ge 0,\; y \ge 0,\; xy + (x - y)(\sqrt{xy} - 2) \ge 0$.

Biến đổi (1) bằng nhân liên hợp:

$$\sqrt{xy + (x - y)(\sqrt{xy} - 2)} - y + \sqrt{x} - \sqrt{y} = 0$$

$$\Leftrightarrow (x - y)\left(\frac{y + \sqrt{xy} - 2}{\sqrt{xy + (x - y)(\sqrt{xy} - 2)} + y} + \frac{1}{\sqrt{x} + \sqrt{y}}\right) = 0 \qquad (3)$$

Từ (2) rút ra:

$$y + \sqrt{xy} = x^2 - x + \frac{4}{x + 1} = x + 1 + \frac{4}{x + 1} + (x - 1)^2 - 2 = \left(\sqrt{x + 1} - \frac{2}{\sqrt{x + 1}}\right)^2 + (x - 1)^2 + 2 \ge 2.$$

Vì vậy biểu thức trong ngoặc lớn ở (3) luôn dương, suy ra $x = y$. Thay $x = y$ vào (2) ta được:

$$x^3 - 2x^2 - 3x + 4 = 0 \Leftrightarrow (x - 1)(x^2 - x - 4) = 0 \Leftrightarrow x = 1 \text{ hoặc } x = \frac{1 \pm \sqrt{17}}{2}.$$

Kết hợp $x = y \ge 0$, hệ có hai nghiệm $(x; y)$ là $(1; 1)$ và $\left(\dfrac{1 + \sqrt{17}}{2}; \dfrac{1 + \sqrt{17}}{2}\right)$. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Có thể chứng minh nhanh $y + \sqrt{xy} - 2 = \dfrac{(x - 1)^2(x + 2)}{x + 1} \ge 0$.

## Bài T8/418

**Đề bài.** *Cho tam giác nhọn $ABC$. Chứng minh $\cos^3 A + \cos^3 B + \cos^3 C + \cos A \cos B \cos C \ge \dfrac{1}{2}$.*

**Lời giải.**

Sử dụng đẳng thức $\cos^2 A + \cos^2 B + \cos^2 C = 1 - 2\cos A \cos B \cos C$ (1), bất đẳng thức cần chứng minh tương đương với

$$\cos^3 A + \cos^3 B + \cos^3 C \ge \frac{1}{2}(\cos^2 A + \cos^2 B + \cos^2 C).$$

Theo AM–GM cho ba số dương:

$$\cos^3 A + \cos^3 A + \frac{1}{8} \ge 3\sqrt[3]{\frac{\cos^6 A}{8}} = \frac{3}{2}\cos^2 A.$$

Viết tương tự cho $B, C$ rồi cộng vế với vế và kết hợp bất đẳng thức quen thuộc $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4}$ (*):

$$2(\cos^3 A + \cos^3 B + \cos^3 C) + \frac{3}{8} \ge \frac{3}{2}(\cos^2 A + \cos^2 B + \cos^2 C) \ge (\cos^2 A + \cos^2 B + \cos^2 C) + \frac{3}{8}.$$

Suy ra điều phải chứng minh. Dấu bằng xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Bất đẳng thức mở rộng được nhờ $\cos^2 A + \cos^2 B + \cos^2 C \ge \dfrac{3}{4} + \dfrac{\sin^2(A-B) + \sin^2(B-C) + \sin^2(C-A)}{12}$, dẫn đến vế phải có thể tăng thêm $\dfrac{\sin^2(A-B) + \sin^2(B-C) + \sin^2(C-A)}{24}$.

## Bài T9/418

**Đề bài.** *Với mỗi số tự nhiên $n$, kí hiệu $S(n)$ là tổng các chữ số thập phân của $n$ và $S_k(n) = \underbrace{S(S(\dots S(n)\dots))}_{k \text{ lần}}$. Tìm tất cả số tự nhiên $n$ thỏa mãn $S_1(n) + S_2(n) + \dots + S_{223}(n) = n$.*

**Lời giải** *(theo bạn Nguyễn Trung Hiếu và Nguyễn Thị Việt Hà, 10 Toán 1, THPT chuyên Hưng Yên).*

Hai tính chất cơ bản: (1) $S(n) \equiv n \pmod 9$; (2) $S(n) \le n$, với dấu bằng khi và chỉ khi $n$ có $1$ chữ số.

- Rõ ràng $n = 0$ thỏa mãn.
- Xét $n \in \mathbb{N}^*$ có $k$ chữ số ($k \ge 1$). Khi đó $S_1(n) \ge S_2(n) \ge \dots \ge S_{223}(n)$, suy ra $n \le 223 S_1(n) \le 223 \cdot 9k = 2007k$ (1).
  - Nếu $n = 10^k - 1$ thì $10^k - 1 \le 2007k \Rightarrow k \le 3$.
  - Nếu $n$ có ít nhất một chữ số nhỏ hơn $9$ thì $S_1(n) \le 9k - 1$ và $n \ge 10^{k-1}$, nên $10^{k-1} \le 2007k - 223 \Rightarrow k \le 4$.

Suy ra $k \le 4$ và $S_1(n) \le 9k = 36$ (2). Hơn nữa $n \equiv 223n \pmod 9 \Rightarrow 222n \;\vdots\; 9 \Rightarrow n \;\vdots\; 3 \Rightarrow S_t(n) \;\vdots\; 3$ với mọi $t \ge 1$ (3).

Từ (2) và (3), $S_1(n) \in \{3, 6, 9, \dots, 36\}$, kéo theo $S_2(n)$ có $1$ chữ số, tức $S_2(n) = \dots = S_{223}(n) = a \in \{3, 6, 9\}$.

- **Với $a = 3$:** $S_1(n) + 666 = n \Rightarrow 666 < n \le 702 \Rightarrow 7 \le S_1(n) \le 24$. Kết hợp $S_1(n) \equiv 3 \pmod 9$ được $S_1(n) \in \{12, 21\}$. Thử $n = 678$ (loại), $n = 687$ (thỏa mãn).
- **Với $a = 6$:** $S_1(n) + 1332 = n \Rightarrow 1332 < n \le 1368 \Rightarrow 8 \le S_1(n) \le 18$. Do $S_1(n) \equiv 6 \pmod 9$ nên $S_1(n) = 15 \Rightarrow n = 1347$ (thỏa mãn).
- **Với $a = 9$:** $S_1(n) + 1998 = n \Rightarrow 2007 \le n \le 2034 \Rightarrow S_1(n) \le S(2029) = 13$ (tối đa $14$). Do $S_1(n) \equiv 9 \pmod 9$ nên $S_1(n) = 9 \Rightarrow n = 2007$ (thỏa mãn).

*Kết luận:* $n \in \{0;\; 687;\; 1347;\; 2007\}$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Ngoài hai bạn trên, còn có các bạn ở Phú Thọ, Vĩnh Phúc, Nghệ An, Bà Rịa – Vũng Tàu, Phú Yên, Cần Thơ giải đúng và đầy đủ.

## Bài T10/418

**Đề bài.** *Có tồn tại hay không tập hợp $X$ gồm $2012$ số tự nhiên sao cho tổng của một số phần tử bất kì (khác rỗng) trong $X$ đều là lũy thừa bậc $k$ ($k \ge 2$) của một số nguyên dương?*

**Lời giải** *(theo bạn Hoàng Đỗ Kiên, 11A1, THPT chuyên Vĩnh Phúc).*

Ta chứng minh kết quả tổng quát cho mọi số nguyên dương $s$: tồn tại tập $X$ gồm $s$ số tự nhiên thỏa mãn điều kiện bài toán.

Đặt $n = \dfrac{s(s + 1)}{2}$ và chọn $n$ số nguyên tố phân biệt $p_1 < p_2 < \dots < p_n$. Theo Định lí thặng dư Trung Hoa, với mỗi $i \in \{1, 2, \dots, n\}$ tồn tại số nguyên dương $\alpha_i$ sao cho $\alpha_i \;\vdots\; p_j$ ($\forall j \ne i$) và $\alpha_i + 1 \;\vdots\; p_i$.

Đặt $k = 1^{\alpha_1} 2^{\alpha_2} \cdots n^{\alpha_n}$ và chọn $X = \{k, 2k, 3k, \dots, sk\}$. Tổng của một tập con khác rỗng bất kì của $X$ đều có dạng $tk$ với $t \in \{1, 2, \dots, n\}$. Khi đó

$$tk = 1^{\alpha_1} 2^{\alpha_2} \cdots (t - 1)^{\alpha_{t-1}} t^{\alpha_t + 1} (t + 1)^{\alpha_{t+1}} \cdots n^{\alpha_n}.$$

Vì mọi số mũ $\alpha_1, \dots, \alpha_{t-1}, \alpha_t + 1, \alpha_{t+1}, \dots, \alpha_n$ đều chia hết cho $p_t$, nên $tk = a^{p_t}$ với $a \in \mathbb{N}^*$ và $p_t \ge 2$. Vậy tập $X$ tồn tại. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Hai bạn Hồ Anh Minh và Trịnh Hà Hằng (THPT chuyên Lam Sơn, Thanh Hóa) cũng có lời giải đúng.

## Bài T11/418

**Đề bài.** *Tìm tất cả hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f\!\left(\dfrac{xf(y)}{2}\right) + f\!\left(\dfrac{yf(x)}{2}\right) = 4xy$ với mọi $x, y \in \mathbb{R}$ (1).*

**Lời giải.**

Thay $x = y = 0$ vào (1) được $f(0) = 0$. Thay $x = y = t$ vào (1) được

$$f\!\left(\frac{tf(t)}{2}\right) = 2t^2, \quad \forall t \in \mathbb{R} \qquad (2)$$

Từ (2) chứng minh $f$ đơn ánh: nếu $f(x) = f(y)$ thì $xf(x) = xf(y)$ và $yf(x) = yf(y)$, suy ra $f\!\left(\frac{xf(y)}{2}\right) = 2x^2$ và $f\!\left(\frac{yf(x)}{2}\right) = 2y^2$. Cộng lại và dùng (1) thu được $4xy = 2x^2 + 2y^2 \Leftrightarrow x = y$.

Thay $t = 1$ vào (2) được $\dfrac{1}{2}f\!\left(\dfrac{f(1)}{2}\right) = 1$, nên $\dfrac{1}{2}\dfrac{f(1)}{2}f\!\left(\dfrac{f(1)}{2}\right) = \dfrac{f(1)}{2}$. Tác động $f$ hai vế kết hợp (2) và tính đơn ánh cho $2\left(\dfrac{f(1)}{2}\right)^2 = 2 \Leftrightarrow f(1) = \pm 2$.

- **Trường hợp $f(1) = 2$:** Cho $y = 1$ trong (1) được $f\!\left(\frac{f(x)}{2}\right) = 4x - f(x) = 2x + z$ với $z = 2x - f(x)$. Khi đó $f\!\left(x - \frac{z}{2}\right) = 2x + z$. Tác động tiếp quy tắc này:

$$f\!\left(x + \frac{z}{2}\right) = f\!\left(\frac{f(x - z/2)}{2}\right) = 2\left(x - \frac{z}{2}\right) + z = 2x,$$

$$f(x) = f\!\left(\frac{1}{2}f\!\left(x + \frac{z}{2}\right)\right) = 2x + 2z \Rightarrow f(x) = 2x, \; \forall x \in \mathbb{R}.$$

- **Trường hợp $f(1) = -2$:** Thay $t = -x$ vào (2) rồi dùng tính đơn ánh suy ra $f(-x) = -f(x)$ với mọi $x$. Làm tương tự với $y = 1$ và $t = 2x + f(x)$ thu được $f(x) = -2x$ với mọi $x \in \mathbb{R}$.

Thử lại cả hai hàm $f(x) = 2x$ và $f(x) = -2x$ đều thỏa mãn. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Có thể đặt $g(t) = \dfrac{f(t)}{2}$ để đưa về phương trình quen thuộc $g(xg(y)) + g(yg(x)) = 2xy$.

## Bài T12/418

**Đề bài.** *Cho đường tròn $(K)$ nằm trong đường tròn $(O)$. Hai đường tròn $(O_1), (O_2)$ di động sao cho chúng tiếp xúc ngoài với nhau tại $M$, cùng tiếp xúc trong với $(O)$ và cùng tiếp xúc ngoài với $(K)$. Chứng minh $M$ luôn thuộc một đường tròn cố định.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/422/figures/10-t12-418.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/418 bằng phép nghịch đảo">
</figure>

Lấy điểm $I \in (K)$ và xét phép nghịch đảo $N_I^{\mathcal{P}_{I/(O)}}$ tâm $I$, phương tích $\mathcal{P}_{I/(O)}$. Qua phép nghịch đảo này, $(O)$ bất biến; $(K)$ biến thành đường thẳng $(K)^*$ không cắt $(O)$; $(O_1), (O_2)$ biến thành $(O_1)^*, (O_2)^*$ tiếp xúc ngoài nhau tại $M^*$, tiếp xúc ngoài với $(O)$ tại $A, B$ và tiếp xúc với $(K)^*$ tại $C, D$.

Gọi $I_1, I_2$ là tâm và $R_1, R_2$ là bán kính của $(O_1)^*, (O_2)^*$; $R$ là bán kính của $(O)$; $H$ là hình chiếu của $O$ lên $(K)^*$; $S, E$ là giao điểm của $OH$ với $(O)$ ($E$ thuộc đoạn $SH$).

Vì $\overrightarrow{OS}$ ngược hướng với $\overrightarrow{I_1 C}$ và $\overrightarrow{I_2 D}$, các phép vị tự $V_A^{-R_1/R}$ và $V_B^{-R_2/R}$ biến $(O)$ thành $(O_1)^*, (O_2)^*$ và biến $S$ thành $C, D$, nên $A \in SC$ và $B \in SD$.

Do $\widehat{SAE} = \widehat{EHC} = 90^\circ$ và $\widehat{SBE} = \widehat{EHD} = 90^\circ$, các tứ giác $AEHC$ và $BEHD$ nội tiếp, suy ra

$$\mathcal{P}_{S/(O_1)^*} = \overline{SA}\cdot\overline{SC} = \overline{SE}\cdot\overline{SH} = \overline{SB}\cdot\overline{SD} = \mathcal{P}_{S/(O_2)^*}.$$

Kết hợp $\mathcal{P}_{M^*/(O_1)^*} = 0 = \mathcal{P}_{M^*/(O_2)^*}$, đường thẳng $SM^*$ là trục đẳng phương (tiếp tuyến chung tại $M^*$) của $(O_1)^*$ và $(O_2)^*$. Suy ra $SM^{*2} = SE \cdot SH$, nghĩa là $M^*$ thuộc đường tròn cố định $(L)$ tâm $S$ bán kính $\sqrt{SE \cdot SH}$ (1).

Mặt khác $I$ nằm trong $(O)$ mà $(O)$ nằm trong $(L)$, nên $I \notin (L)$ (2). Từ (1) và (2) suy ra $M$ thuộc đường tròn cố định $N_I^{\mathcal{P}_{I/(O)}}((L))$. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn giải bằng nghịch đảo hoặc tính toán vectơ, định lí Stewart, tọa độ.

## Bài L1/418

**Đề bài.** *Một vật nhỏ khối lượng $m$ nằm yên tại $O$ trên mặt phẳng ngang, được truyền vận tốc ban đầu $v_0$. Xác định:*

a) *Công suất trung bình của lực ma sát trong suốt quá trình chuyển động, biết $k = 0{,}27$; $m = 1{,}0\text{ kg}$; $v_0 = 1{,}5\text{ m/s}$.*
b) *Công suất tức thời cực đại của lực ma sát khi hệ số ma sát thay đổi theo $k = bx$ ($b$ hằng số, $x$ là khoảng cách tới $O$).*

**Lời giải.**

a) Gia tốc $a = -kg$, thời gian chuyển động đến khi dừng $t = \dfrac{v_0}{kg}$. Công lực ma sát $A = -\dfrac{mv_0^2}{2}$. Độ lớn công suất trung bình:

$$N_{\text{tb}} = \frac{|A|}{t} = \frac{kmgv_0}{2} \approx 2\text{ (W)}.$$

b) Phương trình chuyển động: $-kmg = m\dfrac{dv}{dt} \Leftrightarrow -bgx\dfrac{dx}{v} = dv \Leftrightarrow -bgx\,dx = v\,dv$. Lấy tích phân từ $(0, v_0)$ đến $(x, v)$ được $v = \sqrt{v_0^2 - bgx^2}$.

Độ lớn công suất tức thời của lực ma sát:

$$N = |F_{\text{ms}} \cdot v| = bmgx\sqrt{v_0^2 - bgx^2} = bmg \cdot \frac{x\sqrt{bg}\sqrt{v_0^2 - bgx^2}}{\sqrt{bg}} \le bmg \cdot \frac{v_0^2}{2\sqrt{bg}} = \frac{mv_0^2}{2}\sqrt{bg}.$$

Vậy $N_{\max} = \dfrac{mv_0^2}{2}\sqrt{bg}$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Nhiều bạn ở Bình Định, Đồng Tháp, Nghệ An, Nam Định giải đúng.

## Bài L2/418

**Đề bài.** *Hai thấu kính $O_1, O_2$ có tiêu cự $f_1, f_2$ đặt đồng trục cách nhau $L = 12\text{ cm}$. Đặt vật $AB$ trước $O_1$ cách $O_1$ đoạn $d_1 = 12\text{ cm}$ thì sau $O_2$ cách $O_2$ đoạn $8\text{ cm}$ thu được ảnh thật $A_2B_2$. Tráo vị trí $O_1, O_2$ thì sau $O_1$ cách $O_1$ đoạn $6\text{ cm}$ thu được ảnh thật $A_3B_3$. Tìm $f_1, f_2$ và độ phóng đại $k, k'$.*

**Lời giải** *(theo bạn Nguyễn Ngọc Minh, 11A3, THPT Thái Hòa, Nghệ An).*

- **Trường hợp 1 ($O_1$ trước $O_2$):** $d'_1 = \dfrac{12f_1}{12 - f_1}$, $d_2 = 12 - d'_1 = \dfrac{144 - 24f_1}{12 - f_1}$, và

$$d'_2 = \frac{d_2 f_2}{d_2 - f_2} = \frac{8(18f_2 - 3f_1 f_2)}{144 - 24f_1 - 12f_2 + f_1 f_2} = 8 \Rightarrow 2f_1 f_2 - 12f_1 - 15f_2 + 72 = 0 \qquad (1)$$

- **Trường hợp 2 ($O_2$ trước $O_1$):** Tương tự $d'_2 = 6$ dẫn đến

$$5f_1 f_2 - 36f_1 - 24f_2 + 144 = 0 \qquad (2)$$

Giải hệ (1)–(2) thu được hai cặp nghiệm: $(f_1, f_2) = (3\text{ cm}, 4\text{ cm})$ và $(f_1, f_2) = (12\text{ cm}, 8\text{ cm})$.

- **Tính độ phóng đại:**
  - Với $f_1 = 3\text{ cm},\; f_2 = 4\text{ cm}$: $k = \dfrac{f_1}{f_1 - d_1}\cdot\dfrac{f_2 - d'_2}{f_2} = \dfrac{3}{3 - 12}\cdot\dfrac{4 - 8}{4} = \dfrac{1}{3}$; $k' = \dfrac{f_2}{f_2 - d_1}\cdot\dfrac{f_1 - d'_2}{f_1} = \dfrac{4}{4 - 12}\cdot\dfrac{3 - 6}{3} = \dfrac{1}{2}$.
  - Với $f_1 = 12\text{ cm},\; f_2 = 8\text{ cm}$: vật đặt tại tiêu diện $O_1$ nên $k = -\dfrac{f_2}{f_1} = -\dfrac{2}{3}$; khi đảo lại $k' = \dfrac{8}{8 - 12}\cdot\dfrac{12 - 6}{12} = -1$. $\blacksquare$

*Nhận xét (Nguyễn Văn Thuận):* Các bạn ở Hà Nam, Nam Định, Nghệ An, Thái Bình, Cần Thơ có lời giải tốt.
