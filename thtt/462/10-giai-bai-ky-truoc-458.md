---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 458)"
slug: "10-giai-bai-ky-truoc-458"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 462
month: "12"
year: 2015
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/462/10-giai-bai-ky-truoc-458/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/458

*Tìm các số nguyên dương $x, y$ thỏa mãn: $\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{p}$ với $p$ là số nguyên tố đã cho.*

**Lời giải.** Từ đẳng thức ở giả thiết suy ra $x > p$, $y > p$ và $\dfrac{x + y}{xy} = \dfrac{1}{p}$. Từ đó

$$(x + y)p = xy \Leftrightarrow xy - xp - yp + p^2 = p^2 \Leftrightarrow (x - p)(y - p) = p^2.$$

Do số nguyên tố $p$ chỉ có hai ước số dương là $1$ và $p$ nên xảy ra ba trường hợp sau:
1. $x - p = 1$ và $y - p = p^2$, tức là $x = p + 1$ và $y = p + p^2$;
2. $y - p = 1$ và $x - p = p^2$, tức là $y = p + 1$ và $x = p + p^2$;
3. $x - p = p$ và $y - p = p$, tức là $x = 2p$ và $y = 2p$.

Các số $x, y$ trong cả ba trường hợp trên đều thỏa mãn đẳng thức ở đề bài. $\square$

*Nhận xét (Việt Hải):* Nhiều bạn chưa nêu rõ $x - p > 0, y - p > 0$ hoặc chưa thử lại nghiệm nếu biến đổi không tương đương. Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi, Cần Thơ.

## Bài T2/458

*Cho tam giác nhọn $ABC$ có trực tâm $H$. Gọi $M$ là trung điểm của $BC$. Đường thẳng qua $A$ song song với $MH$ và đường thẳng qua $H$ song song với $MA$ cắt nhau tại $N$. Chứng minh rằng: $AH^2 + BC^2 = MN^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-10-t2-458.svg' | relative_url }}" alt="Hình vẽ Bài T2/458">
</figure>

**Lời giải.** Ta có $AN \parallel HM$, $AM \parallel HN$ nên $\triangle MAN = \triangle NHM$ (g.c.g) $\Rightarrow AN = HM$. Gọi $I$ là giao điểm của $AH$ và $MN$, ta có $\triangle ANI = \triangle HMI$ (g.c.g) $\Rightarrow IA = IH = \dfrac{AH}{2}$, $IN = IM = \dfrac{MN}{2}$.

Gọi $K$ là giao điểm của $BH$ và $AC$, ta có $BK \perp AC$. Trong các tam giác vuông $AKH$ và $BKC$ có $KI$ và $KM$ tương ứng là các trung tuyến ứng với cạnh huyền, nên $IA = IK = \dfrac{AH}{2}$, $MK = MB = \dfrac{BC}{2}$.

Từ đó các tam giác $AIK$ và $BMK$ cân, suy ra $\widehat{IAK} = \widehat{IKA}$, $\widehat{MBK} = \widehat{MKB}$, mà $\widehat{IAK} = \widehat{MBK}$ (cùng phụ với $\widehat{C}$) nên $\widehat{IKA} = \widehat{MKB}$. Do đó

$$\widehat{IKM} = \widehat{IKH} + \widehat{MKB} = \widehat{IKH} + \widehat{IKA} = 90^\circ \Rightarrow \triangle IKM \text{ vuông tại } K.$$

Theo định lý Pythagore ta có $IK^2 + MK^2 = IM^2$ hay $\left(\dfrac{AH}{2}\right)^2 + \left(\dfrac{BC}{2}\right)^2 = \left(\dfrac{MN}{2}\right)^2$, vì vậy $AH^2 + BC^2 = MN^2$ (đpcm). $\square$

*Nhận xét (Nguyễn Xuân Bình):* Một số bạn sử dụng kết quả $AH = 2OM$ ($O$ là tâm ngoại tiếp $\triangle ABC$), tuy nhiên kết quả này cần chứng minh. Tuyên dương các bạn có lời giải ngắn gọn, chính xác đến từ Phú Thọ, Hà Tĩnh, Cần Thơ.

## Bài T3/458

*Cho hai số $a, b$ thỏa mãn:*

$$\begin{cases} a^3 - a^2 + a - 5 = 0 & (1) \\ b^3 - 2b^2 + 2b + 4 = 0 & (2). \end{cases}$$

*Tính $a + b$.*

**Lời giải.** Ta có $(2)$ tương đương với:

$$(b^3 - 3b^2 + 3b - 1) + (b^2 - 2b + 1) + (b - 1) + 5 = 0 \Leftrightarrow (b - 1)^3 + (b - 1)^2 + (b - 1) + 5 = 0 \quad (3).$$

Cộng theo từng vế của $(1)$ và $(3)$ ta được:

$$\big[a^3 + (b - 1)^3\big] + \big[(b - 1)^2 - a^2\big] + (a + b - 1) = 0$$

$$\Leftrightarrow (a + b - 1)\big[a^2 - a(b - 1) + (b - 1)^2 + (b - 1 - a) + 1\big] = 0$$

$$\Leftrightarrow (a + b - 1)(a^2 + b^2 - ab - b + 1) = 0.$$

Ta thấy $2(a^2 + b^2 - ab - b + 1) = (a - b)^2 + a^2 + (b - 1)^2 + 1 > 0$ với mọi $a, b$, nên $a + b - 1 = 0 \Rightarrow a + b = 1$. Vậy $a + b = 1$. $\square$

*Nhận xét (Nguyễn Anh Quân):* Nhiều bạn giải đúng bài này; tòa soạn lưu ý các bạn trình bày riêng từng bài trên các tờ giấy hoặc tệp khác nhau kèm đầy đủ thông tin cá nhân. Tuyên dương các bạn có lời giải tốt nhất từ Phú Thọ, Nghệ An, Vĩnh Phúc, Hà Nội, Thanh Hóa, Quảng Trị, TP. Hồ Chí Minh, Thừa Thiên – Huế, Quảng Ngãi, Hải Phòng, Kon Tum, Hải Dương.

## Bài T4/458

*Từ điểm $M$ nằm ngoài đường tròn $(O)$ vẽ các tiếp tuyến $MA, MB$ đến đường tròn $(O)$ ($A, B$ là các tiếp điểm). $C$ là điểm bất kỳ trên cung nhỏ $AB$ của $(O)$. Các tia $AC$ và $BC$ lần lượt cắt $MB$ và $MA$ tại $D$ và $E$. Chứng minh rằng đường tròn ngoại tiếp của các tam giác $ACE, BCD, OCM$ đồng quy tại một điểm thứ hai khác $C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-10-t4-458.svg' | relative_url }}" alt="Hình vẽ Bài T4/458">
</figure>

**Lời giải.** Kí hiệu $(XYZ)$ là đường tròn ngoại tiếp tam giác $XYZ$. Gọi $F$ là giao điểm thứ hai của các đường tròn $(ACE)$ và $(BCD)$. Ta sẽ chứng minh $F$ thuộc đường tròn $(OCM)$, hay tứ giác $OMCF$ nội tiếp.

Ta có $\widehat{BDF} = \widehat{BCF} = \widehat{FAE}$ nên tứ giác $AFDM$ nội tiếp. Tương tự $\widehat{AEF} = \widehat{ACF} = \widehat{FBM}$ nên tứ giác $BFEM$ nội tiếp. Từ đó ta có

$$\widehat{CFM} = \widehat{CFE} - \widehat{MFE} = \widehat{CAM} - \widehat{MBE} = \frac{1}{2}\big(\widehat{COA} - \widehat{COB}\big) = \widehat{COK} = \widehat{COM}.$$

Suy ra tứ giác $OMCF$ nội tiếp. Vậy ba đường tròn $(ACE), (BCD)$ và $(OCM)$ cùng đi qua điểm $F$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Thanh Hóa, Nghệ An.

## Bài T5/458

*Tìm tất cả các bộ ba số nguyên dương $(a, b, c)$ thỏa mãn: $(a^5 + b)(a + b^5) = 2^c$.*

**Lời giải.** Do vai trò của hai số nguyên dương $a, b$ như nhau, không giảm tổng quát giả sử $a \ge b \ge 1$. Khi đó $a^5 + b \ge a + b^5 \ge 2$. Từ điều kiện đề bài suy ra $a, b$ cùng chẵn hoặc cùng lẻ, và

$$\begin{cases} a^5 + b = 2^m & (1) \\ a + b^5 = 2^n & (2) \end{cases}$$

với $m, n \in \mathbb{N}^*$, $m \ge n$, $m + n = c$. Cộng theo vế của $(1)$ và $(2)$ ta có

$$(a + b)(a^4 - a^3 b + a^2 b^2 - ab^3 + b^4 + 1) = 2^n(2^{m-n} + 1) \qquad (3).$$

- Nếu $a, b$ cùng chẵn thì $a^4 - a^3 b + a^2 b^2 - ab^3 + b^4 + 1$ là số lẻ, từ $(3)$ suy ra $(a + b) \;\vdots\; 2^n$. Mà $2 + 2 \le a + b \le a + b^5 = 2^n$ nên $a + b = 2^n$ và $b = b^5 \Rightarrow b = 1$, mâu thuẫn với $b$ chẵn.
- Vậy $a, b$ cùng lẻ. Khi đó $a^4 - a^3 b + a^2 b^2 - ab^3 + b^4 + 1$ chia $4$ dư $2$, từ $(3)$ suy ra $(a + b) \;\vdots\; 2^{n-1}$. Mà $1 + 1 \le a + b \le a + b^5 = 2^n$ nên $a + b$ chỉ có thể là $2^{n-1}$ hoặc $2^n$.
  - Nếu $a + b = 2^{n-1}$, kết hợp với $(2)$ suy ra $b^5 - b = 2^{n-1} \Leftrightarrow b(b^4 - 1) = 2^{n-1}$. Suy ra $2^{n-1} \;\vdots\; b$, mà $b$ là số nguyên dương lẻ nên $b = 1$, khi đó $2^{n-1} = 0$, vô lí.
  - Nếu $a + b = 2^n$, kết hợp với $(2)$ suy ra $b = b^5 \Rightarrow b = 1$. Thay vào $(1)$ và $(2)$ ta có $a^5 + 1 = 2^m$, $a + 1 = 2^n$. Từ đó $a^4 - a^3 + a^2 - a + 1 = 2^{m-n}$ $(4)$. Do $a$ lẻ nên vế trái $(4)$ lẻ, suy ra $2^{m-n} = 1 \Leftrightarrow m = n$, do đó $a^5 + 1 = a + 1 \Rightarrow a = 1$. Thay $a = b = 1$ tìm được $c = 2$.

Vậy có đúng một bộ ba số nguyên dương $(a, b, c) = (1, 1, 2)$ thỏa mãn đề bài. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Đa số bạn giải tương tự cách trên; tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Nghệ An, Thanh Hóa.

## Bài T6/458

*Giải hệ phương trình:*

$$\begin{cases} x + y + z + \sqrt{xyz} = 4 \\ \sqrt{2x} + \sqrt{3y} + \sqrt{3z} = \dfrac{7\sqrt{2}}{2} \\ x = \min(x, y, z). \end{cases}$$

**Lời giải.**

*Cách 1.* ĐK: $x, y, z \ge 0$. Đặt $\sqrt{x} = a, \sqrt{y} = b, \sqrt{z} = c \Rightarrow a, b, c \ge 0$. Hệ trở thành:

$$\begin{cases} a^2 + b^2 + c^2 + abc = 4 & (1) \\ a\sqrt{2} + (b + c)\sqrt{3} = \dfrac{7\sqrt{2}}{2} & (2) \\ a = \min(a, b, c) & (3). \end{cases}$$

Từ $(1)$ và $(3)$ suy ra $4 = a^2 + b^2 + c^2 + abc \ge 3a^2 + a^3 \Rightarrow a^3 + 3a^2 - 4 \le 0 \Leftrightarrow (a - 1)(a + 2)^2 \le 0 \Leftrightarrow a \le 1 \Rightarrow a - 2 < 0$.

Mặt khác,

$$4 = a^2 + (b + c)^2 + (a - 2)bc \ge a^2 + (b + c)^2 + (a - 2)\cdot \frac{(b + c)^2}{4} = a^2 + \frac{a + 2}{4}(b + c)^2$$

$$\Rightarrow 4 - a^2 \ge \frac{a + 2}{4}(b + c)^2 \Rightarrow b + c \le 2\sqrt{2 - a}.$$

Kết hợp với $(2)$ ta được

$$\frac{7\sqrt{2}}{2} \le a\sqrt{2} + 2\sqrt{3(2 - a)} \Leftrightarrow \frac{7}{2} \le a + \sqrt{6(2 - a)} \Leftrightarrow \big(\sqrt{6(2 - a)} - 3\big)^2 \le 0 \Leftrightarrow a = \frac{1}{2}.$$

Dấu "$=$" xảy ra khi $b = c = \dfrac{\sqrt{6}}{2}$ (thỏa mãn). Vậy hệ đã cho có nghiệm $(x; y; z) = \left(\dfrac{1}{4}; \dfrac{3}{2}; \dfrac{3}{2}\right)$.

*Cách 2* *(Của bạn Vũ Hồng Quân, 12 Toán, THPT chuyên Nguyễn Tất Thành, Yên Bái).* ĐK: $x, y, z \ge 0$. Đặt $x = 4a^2, y = 4b^2, z = 4c^2 \Rightarrow a, b, c \ge 0$ và $a = \min(a, b, c)$. Thay vào hệ ta được:

$$\begin{cases} a^2 + b^2 + c^2 + 2abc = 1 & (4) \\ a\sqrt{2} + b\sqrt{3} + c\sqrt{3} = \dfrac{7\sqrt{2}}{4} & (5). \end{cases}$$

Từ $(4)$ suy ra tồn tại $0 \le \alpha, \beta, \gamma \le \dfrac{\pi}{2}$, $\alpha + \beta + \gamma = \pi$ sao cho $a = \cos\alpha, b = \cos\beta, c = \cos\gamma$. Thay vào $(5)$:

$$\frac{7\sqrt{2}}{4} = \sqrt{2}\cos\alpha + \sqrt{3}(\cos\beta + \cos\gamma) = 2\sqrt{3}\cos\frac{\beta + \gamma}{2}\cos\frac{\beta - \gamma}{2} - \sqrt{2}\cos(\beta + \gamma)$$

$$\le 2\sqrt{3}\cos\frac{\beta + \gamma}{2} - 2\sqrt{2}\cos^2\frac{\beta + \gamma}{2} + \sqrt{2} \Leftrightarrow \left(\cos\frac{\beta + \gamma}{2} - \frac{\sqrt{6}}{4}\right)^2 \le 0$$

$$\Rightarrow \begin{cases} \beta = \gamma \\ \cos\dfrac{\beta + \gamma}{2} = \dfrac{\sqrt{6}}{4} \end{cases} \Leftrightarrow \begin{cases} b = c = \dfrac{\sqrt{6}}{4} \\ a = \dfrac{1}{4} \end{cases} \Rightarrow \begin{cases} x = \dfrac{1}{4} \\ y = z = \dfrac{3}{2} \end{cases} \text{ (thỏa mãn). } \square$$

*Nhận xét (Trần Hữu Nam):* Cách giải bằng lượng giác của bạn Vũ Hồng Quân rất gọn gàng và độc đáo. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Nam Định, Phú Thọ, Bắc Ninh, Hưng Yên, Thái Bình, Nghệ An, Thừa Thiên – Huế, Bình Định, Đồng Tháp, Phú Yên.

## Bài T7/458

*Cho hình thoi $ABCD$ có góc $\widehat{BAD} = 120^\circ$. Gọi $M$ là điểm thay đổi trên cạnh $BD$; $H$ và $K$ lần lượt là hình chiếu vuông góc của $M$ trên các đường thẳng $AB, AD$; $N$ là trung điểm đoạn $HK$. Chứng minh rằng đường thẳng $MN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/figures/fig-10-t7-458.svg' | relative_url }}" alt="Hình vẽ Bài T7/458">
</figure>

**Lời giải.** Trên nửa mặt phẳng bờ $BD$ chứa $A$, lấy điểm $E$ sao cho $\triangle BED$ đều thì $E$ là điểm cố định. Gọi $P, Q$ lần lượt là giao điểm của $MH, MK$ với $BE$ và $DE$; $I$ là giao điểm của $PQ$ và $EM$.

Dễ thấy $EB \perp BC$, $MK \perp AD \Rightarrow MK \perp BC$, do đó $EB \parallel MK$. Tương tự $ED \parallel MH$, suy ra tứ giác $EPMQ$ là hình bình hành, nên $I$ là trung điểm của $PQ$ $(1)$.

Mặt khác, vì $\widehat{PBH} = \widehat{MBH} = 30^\circ \Rightarrow \triangle BPM$ cân tại $B \Rightarrow HM = HP$. Chứng minh tương tự có $KM = KQ$, suy ra $HK$ là đường trung bình của $\triangle MPQ \Rightarrow HK \parallel PQ$ $(2)$.

Từ $(1), (2)$ và chú ý đến $NH = NK$ ta thấy ba điểm $M, N, I$ thẳng hàng. Từ đó $M, N, E$ thẳng hàng. Tóm lại đường thẳng $MN$ luôn đi qua điểm $E$ cố định. $\square$

*Nhận xét (Hồ Quang Vinh):* Cách giải hình học thuần túy trên phù hợp với cả học sinh THCS; phần lớn lời giải gửi về dùng vectơ hoặc tọa độ. Tuyên dương các bạn có lời giải gọn từ Hà Nội, Vĩnh Phúc, Yên Bái, Hưng Yên, Phú Thọ, Nghệ An, Bình Định, Long An, Vĩnh Long.

## Bài T8/458

*Cho tam giác $ABC$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức:*

$$P = \cos^2 2A\cdot \cos^2 2B\cdot \cos^2 2C + \frac{\cos 4A\cdot \cos 4B\cdot \cos 4C}{8}.$$

**Lời giải.** Nhận thấy trong ba số $2\cos 4A + 1$; $2\cos 4B + 1$; $2\cos 4C + 1$ luôn tồn tại hai số không trái dấu nhau. Giả sử hai số đó là $2\cos 4A + 1$ và $2\cos 4B + 1$. Suy ra $(2\cos 4A + 1)(2\cos 4B + 1) \ge 0$. Ta có:

$$\begin{aligned}
8P &= 8\cos^2 2A\cos^2 2B\cos^2 2C + \cos 4A\cos 4B\cos 4C \\
&= 2(1 + \cos 4A)(1 + \cos 4B)\cos^2 2C + \cos 4A\cos 4B(2\cos^2 2C - 1) \\
&= (2 + 2\cos 4A + 2\cos 4B + 4\cos 4A\cos 4B)\cos^2 2C - \cos 4A\cos 4B \\
&= (2\cos 4A + 1)(2\cos 4B + 1)\cos^2 2C + \cos^2 2C - \frac{1}{2}\big(\cos 4(A + B) + \cos 4(A - B)\big) \\
&= (2\cos 4A + 1)(2\cos 4B + 1)\cos^2 2C + \cos^2 2C - \frac{1}{2}\cos 4C - \frac{1}{2}\cos 4(A - B) \\
&= (2\cos 4A + 1)(2\cos 4B + 1)\cos^2 2C + \cos^2 2C - \frac{1}{2}(2\cos^2 2C - 1) - \frac{1}{2}\cos 4(A - B) \\
&= (2\cos 4A + 1)(2\cos 4B + 1)\cos^2 2C + \frac{1 - \cos 4(A - B)}{2} \ge 0.
\end{aligned}$$

Suy ra $P \ge 0$. Dấu đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} (2\cos 4A + 1)(2\cos 4B + 1)\cos 2C = 0 \\ 1 - \cos 4(A - B) = 0 \end{cases} \Leftrightarrow A = B = \frac{\pi}{3} \;\text{ hoặc }\; A = B = \frac{\pi}{6} \;\text{ hoặc }\; A = B = \frac{3\pi}{8}.$$

Vậy $\min P = 0$ khi tam giác $ABC$ đều, hoặc có hai góc bằng $\dfrac{\pi}{6}$, góc còn lại bằng $\dfrac{2\pi}{3}$, hoặc có hai góc bằng $\dfrac{3\pi}{8}$, góc còn lại bằng $\dfrac{\pi}{4}$.

Mặt khác, $P = \cos^2 2A\cos^2 2B\cos^2 2C + \dfrac{\cos 4A\cos 4B\cos 4C}{8} \le 1 + \dfrac{1}{8} = \dfrac{9}{8}$. Dấu bằng xảy ra khi $\cos^2 2A\cos^2 2B\cos^2 2C = 1$ và $\cos 4A\cos 4B\cos 4C = 1$, hệ này vô nghiệm với $A, B, C \in (0; \pi)$. Vậy $P < \dfrac{9}{8}$.

Xét tam giác $ABC$ có $A = B = x$, $C = \pi - 2x$. Ta có

$$\lim_{x \to 0} P = \lim_{x \to 0} \left[\cos^4 2x\cos^2 4x + \frac{\cos^2 4x\cos 8x}{8}\right] = \frac{9}{8}.$$

Do đó $P$ không có giá trị lớn nhất.

*Kết luận:* $\min P = 0$ (tại các tam giác nêu trên); $P$ không có giá trị lớn nhất. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Lưu ý rằng từ $P < \dfrac{9}{8}$ chưa đủ suy ra $P$ không có GTLN; cần chỉ ra một dãy biến có giới hạn tiến tới $\dfrac{9}{8}$. Tuyên dương hai bạn Trần Bá Khôi (Hà Nội) và Nguyễn Mạnh Hiệp (Hưng Yên) có bài giải tốt.

## Bài T9/458

*Tìm số $k$ nhỏ nhất sao cho:*

$$S = a^3 + b^3 + c^3 + kabc - \frac{k + 3}{6}\big[a^2(b + c) + b^2(c + a) + c^2(a + b)\big] \le 0 \qquad (1)$$

*với mọi $a, b, c$ là độ dài ba cạnh của một tam giác.*

**Lời giải.** Xét các tam giác cân $ABC$ với $c = 1$, $a = b = \dfrac{1}{2} + \dfrac{1}{n}$, $n \in \mathbb{N}^*$. Khi đó

$$S = 2a^3 + 1 + ka^2 - \frac{k + 3}{6}\big[2a^2(a + 1) + 2a\big] = a^3 - a^2 - a + 1 - \frac{k}{3}(a^3 - 2a^2 + a) = (a - 1)^2\left[(a + 1) - \frac{k}{3}a\right].$$

Do đó $S \le 0 \Leftrightarrow k \ge \dfrac{3(a + 1)}{a} = \dfrac{3\left(3 + \frac{2}{n}\right)}{1 + \frac{2}{n}}$, $\forall n \in \mathbb{N}^*$. Vì $\lim\limits_{n \to \infty} \dfrac{3 + \frac{2}{n}}{1 + \frac{2}{n}} = 3$ nên suy ra $k \ge 9$.

Ta chứng minh $k = 9$ thỏa mãn $(1)$. Không mất tính tổng quát, coi $a = \max\{a, b, c\}$. Khi đó:

$$\begin{aligned}
S &= a^3 + b^3 + c^3 + 9abc - 2\big[a^2(b + c) + b^2(c + a) + c^2(a + b)\big] \\
&= (a^3 - a^2 b - a^2 c) + (abc + ab^2 - a^2 b) + (abc + ac^2 - a^2 c) \\
&\quad + (abc - b^2 c - bc^2) + b^3 + c^3 - (b^2 c + bc^2) + (6abc - 3ab^2 - 3ac^2) \\
&= a^2(a - b - c) - ab(a - b - c) - ac(a - b - c) + bc(a - b - c) \\
&\quad + (b + c)(b^2 - bc + c^2) - bc(b + c) - 3a(b^2 - 2bc + c^2) \\
&= (a - b - c)(a^2 - ab - ac + bc) + (b + c)(b - c)^2 - 3a(b - c)^2 \\
&= (a - b - c)(a - b)(a - c) + (b - c)^2(b + c - 3a) \le 0.
\end{aligned}$$

Vậy số $k$ nhỏ nhất thỏa mãn bài toán là $k = 9$. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Bài toán có yếu tố giới hạn (tiệm cận); một số bạn sử dụng bất đẳng thức Schur hoặc phương pháp vectơ cho lời giải ngắn gọn. Tuyên dương các bạn có lời giải đúng đến từ Bắc Ninh, Hà Nội, Hưng Yên, Long An, Nam Định, Phú Yên, Quảng Bình, Thái Nguyên, Thanh Hóa, Yên Bái.

## Bài T10/458

*Cho dãy đa thức $(P_n(x))$ thỏa mãn điều kiện: $P_1(x) = 2x$, $P_2(x) = 2(x^2 + 1)$ và $P_n(x) = 2x P_{n-1}(x) - (x^2 - 1)P_{n-2}(x)$, $n \in \mathbb{N}, n \ge 3$. Chứng minh rằng điều kiện cần và đủ để đa thức $P_n(x)$ chia hết cho đa thức $Q(x) = x^2 + 1$ là $n = 4k + 2, k \in \mathbb{N}$.*

**Lời giải** *(Theo bạn Trần Nhật Quang, 11A2 Toán, THPT chuyên KHTN, ĐHQG Hà Nội).* Bằng quy nạp dễ dàng chứng minh được

$$P_n(x) = (x + 1)^n + (x - 1)^n.$$

Xét $n = 4k + r$, $0 \le r \le 3$. Ta có

$$\begin{aligned}
P_n(x) &= (x + 1)^{4k+r} + (x - 1)^{4k+r} = (x + 1)^r\big[(x + 1)^4\big]^k + (x - 1)^r\big[(x - 1)^4\big]^k \\
&= (x + 1)^r\big[(x^2 + 1)(x^2 + 4x + 5) - 4\big]^k + (x - 1)^r\big[(x^2 + 1)(x^2 - 4x + 5) - 4\big]^k \\
&= (x^2 + 1)R_n(x) + (-4)^k\big[(x + 1)^r + (x - 1)^r\big].
\end{aligned}$$

Đặt $H_r(x) = (-4)^k\big[(x + 1)^r + (x - 1)^r\big]$. Ta thấy $P_n(x) \;\vdots\; (x^2 + 1)$ khi và chỉ khi $H_r(x) \;\vdots\; (x^2 + 1)$.
- Với $r = 0$: $H_0(x) = (-4)^k\cdot 2$.
- Với $r = 1$: $H_1(x) = (-4)^k\cdot 2x$.
- Với $r = 2$: $H_2(x) = (-4)^k\cdot 2(x^2 + 1)$.
- Với $r = 3$: $H_3(x) = (-4)^k\cdot 2(x^3 + 3x)$.

Rõ ràng $H_2(x) \;\vdots\; (x^2 + 1)$ và $H_r(x) \not\vdots (x^2 + 1)$ với $r = 0, 1, 3$. Vậy $P_n(x) \;\vdots\; (x^2 + 1)$ khi và chỉ khi $n = 4k + 2$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Cách giải của bạn Trần Nhật Quang ngắn gọn và hay nhất. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Yên Bái, Nam Định, Phú Yên, Nghệ An, Hưng Yên, Long An.

## Bài T11/458

*Cho hàm số $f(n) = 1 + 2n + 3n^2 + \dots + 2016n^{2015}$ và $(t_0, t_1, \dots, t_{2016})$, $(s_0, s_1, \dots, s_{2016})$ là hai hoán vị của $(0, 1, \dots, 2016)$. Chứng minh rằng trong tập hợp $A = \{s_0 f(t_0); s_1 f(t_1); \dots; s_{2016} f(t_{2016})\}$ tồn tại hai số khác nhau có hiệu chia hết cho $2017$.*

**Lời giải.** Để cho gọn ta kí hiệu $2017 = p$, $p$ là số nguyên tố lẻ. Ta có $f(n) = 1 + 2n + 3n^2 + \dots + (p - 1)n^{p-2}$, suy ra

$$(n - 1)f(n) = p\cdot n^{p-1} - (1 + n + n^2 + \dots + n^{p-1}),$$

$$(n - 1)^2 f(n) = p\cdot n^{p-1}(n - 1) - (n^p - 1) \equiv -n^p + 1 \equiv -n + 1 \pmod{p} \quad (\text{theo định lý Fermat}) \quad (1).$$

Do đó nếu $n \in \{0, 1, 2, \dots, p - 1\}$ mà $f(n) \equiv 0 \pmod{p}$ thì $n = 1$ (chú ý $f(1) = \dfrac{(p - 1)p}{2} \;\vdots\; p$ do $p$ lẻ).

Giả sử $n, m \in \{0, 2, \dots, p - 1\}$ mà $f(n) \equiv f(m) \equiv c \pmod{p}$, $c \ne 0$. Từ $(1)$ ta suy ra $(n - 1)c + 1 \equiv (m - 1)c + 1 \equiv 0 \pmod{p} \Rightarrow (n - m)c \equiv 0 \pmod{p} \Rightarrow n = m$. Như vậy $\{f(0), f(1), \dots, f(p - 1)\}$ là một hệ thặng dư đầy đủ (HTĐĐ) $\bmod\, p$.

Giả sử $f(t_i) \equiv a_i \pmod{p}$, $0 \le a_i \le p - 1$, $i = 0, 1, \dots, p - 1$. Theo trên $\{a_0, a_1, \dots, a_{p-1}\}$ là một hoán vị của $\{0, 1, \dots, p - 1\}$.

Ta chứng minh $\{s_0 a_0, s_1 a_1, \dots, s_{p-1} a_{p-1}\}$ không là một HTĐĐ $\bmod\, p$. Phản chứng, giả sử đó là một HTĐĐ $\bmod\, p$. Không mất tính tổng quát giả sử $s_0 = 0$. Suy ra $a_0 = 0$, vì nếu $i \ne 0, a_i = 0 \Rightarrow s_0 a_0 = s_i a_i = 0$, mâu thuẫn. Suy ra

$$s_1 a_1 \cdot s_2 a_2 \cdots s_{p-1} a_{p-1} \equiv (p - 1)! \equiv -1 \pmod{p} \quad (\text{theo định lý Wilson}).$$

Mặt khác $s_1 a_1 \cdot s_2 a_2 \cdots s_{p-1} a_{p-1} = (s_1 s_2 \cdots s_{p-1})(a_1 a_2 \cdots a_{p-1}) = ((p - 1)!)^2 \equiv 1 \pmod{p}$. Do đó ta có mâu thuẫn $-1 \equiv 1 \pmod{p}$. Giả thiết phản chứng sai, suy ra điều phải chứng minh. $\square$

*Nhận xét (Nguyễn Minh Đức):* Bài toán số học sâu sắc, hay. Tuyên dương các bạn có lời giải đúng đến từ Yên Bái, Vĩnh Phúc, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Long An, Phú Yên, Bình Phước.

## Bài T12/458

*Cho tam giác $ABC$ và điểm $M$ bất kỳ. Chứng minh rằng*

$$\frac{1}{BC^2} + \frac{1}{CA^2} + \frac{1}{AB^2} \ge \frac{9}{(MA + MB + MC)^2}.$$

**Lời giải** *(Theo bạn Tạ Khánh Hà, THPT chuyên ĐHSP Hà Nội).* Ta sử dụng bổ đề quen thuộc (điểm Toricelli): Với tam giác $ABC$ và điểm $M$ bất kì, nếu $\widehat{A} \ge 120^\circ$ (tương tự với $\widehat{B}, \widehat{C}$) thì $MA + MB + MC$ nhỏ nhất khi và chỉ khi $M \equiv A$; nếu $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} \le 120^\circ$ thì $MA + MB + MC$ nhỏ nhất khi và chỉ khi $\widehat{BMC} = \widehat{CMA} = \widehat{AMB} = 120^\circ$.

*Trường hợp 1.* $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} \ge 120^\circ$. Không mất tính tổng quát giả sử $\widehat{A} \ge 120^\circ$. Ta có

$$\begin{aligned}
\frac{1}{BC^2} + \frac{1}{CA^2} + \frac{1}{AB^2} &> \frac{1}{(CA + AB)^2} + \frac{1}{2}\left(\frac{1}{CA} + \frac{1}{AB}\right)^2 \\
&\ge \frac{1}{(CA + AB)^2} + \frac{1}{2}\cdot \frac{16}{(CA + AB)^2} = \frac{9}{(CA + AB)^2} \ge \frac{9}{(MA + MB + MC)^2}.
\end{aligned}$$

*Trường hợp 2.* $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} < 120^\circ$. Gọi $M_0$ là điểm Toricelli của $\triangle ABC$. Đặt $x = M_0 A, y = M_0 B, z = M_0 C$. Vì $\widehat{BM_0 C} = \widehat{CM_0 A} = \widehat{AM_0 B} = 120^\circ$ nên theo định lí côsin:

$$BC^2 = y^2 + z^2 + yz; \quad CA^2 = z^2 + x^2 + zx; \quad AB^2 = x^2 + y^2 + xy \qquad (1).$$

Áp dụng bất đẳng thức $\dfrac{x^2}{a} + \dfrac{y^2}{b} + \dfrac{z^2}{c} \ge \dfrac{(x + y + z)^2}{a + b + c}$ ($\forall x, y, z, a, b, c > 0$), ta có:

$$\begin{aligned}
\sum_{x, y, z} \frac{x^2 + y^2 + z^2 + yz + zx + xy}{y^2 + z^2 + yz}
&= \sum_{x, y, z} \frac{y^2 + z^2 + yz + x(x + y + z)}{y^2 + z^2 + yz} \\
&= 3 + (x + y + z)\sum_{x, y, z} \frac{x^2}{x(y^2 + z^2 + yz)} \\
&\ge 3 + (x + y + z)\frac{(x + y + z)^2}{(x + y + z)(yz + zx + xy)} = 3 + \frac{(x + y + z)^2}{yz + zx + xy} \\
&= -6 + \frac{(x + y + z)^2}{yz + zx + xy} + \frac{9(yz + zx + xy)}{(x + y + z)^2} + \frac{9(x^2 + y^2 + z^2 + yz + zx + xy)}{(x + y + z)^2} \\
&\ge -6 + 2\sqrt{\frac{(x + y + z)^2}{yz + zx + xy}\cdot \frac{9(yz + zx + xy)}{(x + y + z)^2}} + \frac{9(x^2 + y^2 + z^2 + yz + zx + xy)}{(x + y + z)^2} \\
&= \frac{9(x^2 + y^2 + z^2 + yz + zx + xy)}{(x + y + z)^2}.
\end{aligned}$$

Do đó $\displaystyle\sum_{x, y, z} \frac{1}{y^2 + z^2 + yz} \ge \frac{9}{(x + y + z)^2}$ $(2)$. *(Ghi chú biên tập: bản in gốc thiếu số 9 ở tử số vế phải của $(2)$.)*

Từ $(1)$ và $(2)$, theo bổ đề trên suy ra $\dfrac{1}{BC^2} + \dfrac{1}{CA^2} + \dfrac{1}{AB^2} \ge \dfrac{9}{(MA + MB + MC)^2}$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều và $M$ là điểm Toricelli của nó. $\square$

*Nhận xét (Nguyễn Minh Hà):* Bài toán khó, chỉ có 5 bạn tham gia giải (từ THPT chuyên ĐHSP Hà Nội và THPT chuyên Phan Bội Châu, Nghệ An).

## Bài L1/458

*Một thấu kính mỏng hai mặt lồi có bán kính bằng nhau. Khoảng cách giữa hai tiêu điểm chính khi đặt thấu kính trong không khí và đặt trong nước lần lượt là $2f_1$ và $2f_2$. Cho chiết suất tuyệt đối của không khí bằng $1$, chiết suất tuyệt đối của nước bằng $n_n$.*
*1) Tính chiết suất tuyệt đối của chất làm thấu kính.*
*2) Đặt thấu kính ngập một nửa trong nước sao cho trục chính vuông góc với mặt phẳng phân cách nước và không khí. Tính khoảng cách giữa hai tiêu điểm chính.*

**Lời giải.**

1) Khi đặt thấu kính trong không khí (khoảng cách hai tiêu điểm chính là $2f_1$):

$$\frac{1}{f_1} = (n - 1)\frac{2}{R} \qquad (1) \quad (\text{với } R \text{ là bán kính mặt cong}).$$

Khi đặt thấu kính trong nước (khoảng cách hai tiêu điểm chính là $2f_2$):

$$\frac{1}{f_2} = \left(\frac{n}{n_n} - 1\right)\frac{2}{R} \qquad (2).$$

Từ $(1)$ và $(2)$ ta có $\dfrac{f_2}{f_1} = \dfrac{n - 1}{\frac{n}{n_n} - 1} \Rightarrow n = \dfrac{f_1 - f_2}{\frac{f_1}{n_n} - f_2}$ *(bản in gốc viết nhầm thành $\dfrac{f_1 - f_2}{\frac{f_2}{n}}$)*.

2) Khi đặt thấu kính ngập một nửa trong nước:
- Trường hợp 1 (môi trường tới là không khí): áp dụng công thức lưỡng chất cầu:
  $$\frac{n - 1}{R} = \frac{1}{d_1} + \frac{n}{d_1'} \quad (3), \qquad \frac{n_n - n}{-R} = \frac{n}{d_2} + \frac{n_n}{d_2'} \quad (4).$$
  Vì thấu kính mỏng nên $d_1' = -d_2$, $d_1 = \infty$, từ $(3)$ và $(4)$ suy ra:
  $$\frac{n_n}{f_1'} = \frac{n - 1}{R} + \frac{n - n_n}{R} = \frac{1}{2f_1} + \frac{n_n}{2f_2} \Rightarrow f_1' = \frac{2f_1 f_2 n_n}{f_2 + n_n f_1}.$$
- Trường hợp 2 (môi trường tới là nước): tương tự
  $$\frac{1}{f_2'} = \frac{n - n_n}{R} + \frac{n - 1}{R} = \frac{n_n}{2f_2} + \frac{1}{2f_1} \Rightarrow f_2' = \frac{2f_1 f_2}{f_2 + n_n f_1}.$$

Suy ra khoảng cách giữa hai tiêu điểm là $\Delta f = f_1' + f_2' = \dfrac{2f_1 f_2 (n_n + 1)}{f_2 + n_n f_1}$. $\square$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn có lời giải đúng đến từ Nam Định, Khánh Hòa, Bình Phước.

## Bài L2/458

*Một quả cầu lớn dẫn điện có bán kính $R = 0{,}2\text{ m}$ được tích điện đến $V = 1000\text{ V}$. Một quả cầu nhỏ dẫn điện có bán kính $r = 0{,}1\text{ m}$ chưa tích điện, có gắn tay cầm cách điện. Cho hai quả cầu tiếp xúc với nhau rồi đưa quả cầu nhỏ ra xa và cho nó phóng điện hết điện tích thu được. Sau đó lại cho hai quả cầu tiếp xúc nhau. Hỏi cần làm như vậy bao nhiêu lần để điện thế quả cầu lớn còn lại bằng $V' = 905\text{ V}$.*

**Lời giải.** Gọi $V_1$ là điện thế của quả cầu lớn (cũng bằng điện thế quả cầu nhỏ) sau lần tiếp xúc thứ nhất. Điện tích ban đầu của quả cầu lớn là $Q = \dfrac{VR}{k}$. Sau lần tiếp xúc thứ nhất, điện tích của quả cầu lớn và nhỏ lần lượt là $Q_1 = \dfrac{V_1 R}{k}$, $Q_2 = \dfrac{V_1 r}{k}$. Do bảo toàn điện tích $Q = Q_1 + Q_2$ nên

$$V_1 = \frac{VR}{R + r}.$$

Tương tự, sau lần tiếp xúc thứ $2$: $V_2 = V\left(\dfrac{R}{R + r}\right)^2$, và sau lần tiếp xúc thứ $n$:

$$V_n = V\left(\frac{R}{R + r}\right)^n \implies n = \log_{\left(\frac{R}{R+r}\right)}\left(\frac{V_n}{V}\right).$$

Thay $V_n = V' = 905\text{ V}$, $V = 1000\text{ V}$, $R = 0{,}2\text{ m}$, $r = 0{,}1\text{ cm}$ ta tìm được $n \approx 20$ lần. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Do đề bài in nhầm $r = 0{,}1\text{ cm}$ thành $r = 0{,}1\text{ m}$ nên một số bạn có đáp số không hợp lý; tòa soạn xin lỗi bạn đọc. Tuyên dương các bạn có lời giải đúng: Nguyễn Nam Khánh (Nam Định) và Nguyễn Kim Hoàng (Khánh Hòa).
