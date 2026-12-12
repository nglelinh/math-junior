---
layout: thtt_article
title: "Từ bài toán tự luận xây dựng câu hỏi theo dạng thức 2 trong cấu trúc đề thi tốt nghiệp THPT từ năm 2025"
slug: "tu-bai-toan-tu-luan-xay-dung-cau-hoi-dang-thuc-2-thpt-2025"
section: "Diễn đàn Dạy học Toán"
author: "Nguyễn Thanh Giang – Quách Thị Tuyết Nhung (GV THPT chuyên Hưng Yên)"
issue: 574
month: 4
year: 2025
magazine_pages: "15–20, 42"
pages: "15–20, 42"
lang: vi
permalink: /thtt/574/tu-bai-toan-tu-luan-xay-dung-cau-hoi-dang-thuc-2-thpt-2025/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Theo phương án tổ chức Kỳ thi và xét công nhận tốt nghiệp trung học phổ thông từ năm 2025 (Quyết định số 4068/QĐ-BGDĐT ngày 28/11/2023 của Bộ GDĐT), môn Toán với hình thức thi trắc nghiệm 3 dạng thức được sử dụng trong đề thi. Dạng thức 2: Câu hỏi trắc nghiệm dạng Đúng/Sai, mỗi câu hỏi có 4 ý, thí sinh phải trả lời Đúng/Sai đối với từng ý của câu hỏi. Dạng thức này đòi hỏi thí sinh phải có năng lực, kiến thức kỹ năng toàn diện mới đạt được điểm tối đa, hạn chế được việc dùng "mẹo mực" chọn đáp án từ các phương án nhiễu như của dạng trắc nghiệm nhiều lựa chọn. Xác suất đánh ngẫu nhiên đạt điểm tối đa là $1/16$, nhỏ hơn $4$ lần so với dạng thức trắc nghiệm nhiều lựa chọn. Dạng thức 2 qua thực tế cho thấy phù hợp với việc thiết kế đề thi theo định hướng đánh giá năng lực, đồng thời nâng cao khả năng phân loại thí sinh.

Bài viết này trình bày cách xây dựng câu hỏi theo dạng thức 2 xuất phát từ bài toán tự luận quen thuộc. Bài viết có tham khảo tài liệu Tập huấn sách giáo khoa môn Toán theo Chương trình GDPT 2018 (Bộ sách SGK: Kết nối tri thức với cuộc sống và Chân trời sáng tạo).

### Cách 1: Bắt đầu từ một bài tự luận có yêu cầu giải quyết vấn đề cụ thể. Chia quy trình giải quyết vấn đề thành 4 bước, gắn mỗi bước với một câu hỏi.

**Thí dụ 1.** *Xét chiều biến thiên của hàm số*
$$y = \frac{x^2 + x - 1}{x - 1}.$$

**Lời giải.** Tập xác định: $D = \mathbb{R} \setminus \{1\}$. Ta có:
$$y = \frac{x^2 + x - 1}{x - 1} \Rightarrow y' = \frac{x^2 - 2x}{(x - 1)^2} = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = 2 \end{array}\right..$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig01.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 1 — Cách 1">
</figure>

Vậy hàm số đồng biến trên mỗi khoảng $(-\infty; 0), (2; +\infty)$ và nghịch biến trên mỗi khoảng $(0; 1), (1; 2)$.

**Khi đó có thể ra câu hỏi dạng thức 2 như sau:**
*Cho hàm số $y = \dfrac{x^2 + x - 1}{x - 1}$.*
- a) *Tập xác định của hàm số là $D = \mathbb{R} \setminus \{1\}$.*
- b) *Phương trình $y' = 0$ có hai nghiệm nguyên.*
- c) *Hàm số đồng biến trên mỗi khoảng $(0; 1)$ và $(2; +\infty)$.*
- d) *Hàm số nghịch biến trên mỗi khoảng $(0; 1)$ và $(1; 2)$.*

**Thí dụ 2.** *Tìm giá trị lớn nhất của hàm số $y = \cos 2x + 2\sin x$ trên đoạn $\left[0; \dfrac{\pi}{2}\right]$.*

**Lời giải.** Xét hàm số $y = \cos 2x + 2\sin x$ trên $\left[0; \dfrac{\pi}{2}\right]$. Ta có:
$$y' = -2\sin 2x + 2\cos x = -4\sin x \cos x + 2\cos x = 2\cos x(-2\sin x + 1).$$
Ta có:
$$y' = 0 \Leftrightarrow \left[\begin{array}{l} \cos x = 0 \\ \sin x = \dfrac{1}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{2} + k\pi \\ x = \dfrac{\pi}{6} + k2\pi \\ x = \dfrac{5\pi}{6} + k2\pi \end{array}\right. \quad (k \in \mathbb{Z}).$$
Xét trên đoạn $\left[0; \dfrac{\pi}{2}\right]$, $y' = 0$ có các nghiệm $x = \dfrac{\pi}{6}; \; x = \dfrac{\pi}{2}$. Ta có: $y(0) = 1; \; y\left(\dfrac{\pi}{2}\right) = 1; \; y\left(\dfrac{\pi}{6}\right) = \dfrac{3}{2}$.
Suy ra $\max\limits_{\left[0; \frac{\pi}{2}\right]} y = \dfrac{3}{2}$.

**Khi đó có thể ra câu hỏi dạng thức 2 như sau:**
*Cho hàm số $f(x) = \cos 2x + 2\sin x$.*
- a) *$f'(x) = 2\cos x(-2\sin x + 1)$.*
- b) *$f'(x) = 0 \Leftrightarrow \cos x = 0 \Leftrightarrow x = \dfrac{\pi}{2} + k\pi, k \in \mathbb{Z}$.*
- c) *Xét trên đoạn $\left[0; \dfrac{\pi}{2}\right]$, $y' = 0$ có các nghiệm $x = \dfrac{\pi}{6}; \; x = \dfrac{\pi}{2}$.*
- d) *Giá trị lớn nhất của hàm số $y = \cos 2x + 2\sin x$ trên đoạn $\left[0; \dfrac{\pi}{2}\right]$ là $2$.*

**Thí dụ 3.** *Cho tứ diện đều $ABCD$ có cạnh bằng $a$, $M$ là trung điểm cạnh $BC$. Tính góc giữa $AB$ và $DM$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig02.svg' | relative_url }}" alt="Hình vẽ tứ diện đều ABCD — Thí dụ 3 Cách 1">
</figure>

Gọi $N$ là trung điểm của $AC$. Khi đó $MN$ là đường trung bình của $\triangle ABC$, và do đó:
$$\begin{cases} MN \parallel AB \quad (*) \\ MN = \dfrac{1}{2}AB = \dfrac{a}{2}. \end{cases}$$
Vì $\triangle BCD$ và $\triangle ACD$ là các tam giác đều cạnh bằng $a$ nên $MD = ND = \dfrac{a\sqrt{3}}{2}$.
Từ $(*)$ suy ra: $(AB, DM) = (MN, DM)$.
Xét $\triangle MND$ có:
$$\cos\widehat{DMN} = \frac{MN^2 + MD^2 - ND^2}{2MN \cdot MD} = \frac{\left(\dfrac{a}{2}\right)^2 + \left(\dfrac{a\sqrt{3}}{2}\right)^2 - \left(\dfrac{a\sqrt{3}}{2}\right)^2}{2 \cdot \dfrac{a}{2} \cdot \dfrac{a\sqrt{3}}{2}} = \frac{\sqrt{3}}{6} > 0$$
$\Rightarrow \widehat{DMN}$ là góc nhọn. Vậy $(AB, DM) = (MN, DM) = \widehat{DMN}$ nên $\cos(AB, DM) = \dfrac{\sqrt{3}}{6}$.

**Khi đó có thể ra câu hỏi dạng thức 2 như sau:**
*Cho tứ diện đều $ABCD$ có cạnh bằng $a$, $M$ là trung điểm cạnh $BC$, $N$ là trung điểm của $AC$. Khi đó:*
- a) *$MN \parallel AB$.*
- b) *$MD = ND = \dfrac{a\sqrt{2}}{2}$.*
- c) *$(AB, DM) = (MN, DM)$.*
- d) *$\cos(AB, DM) = \dfrac{\sqrt{3}}{3}$.*

**Thí dụ 4.** *Một chất điểm đang chuyển động với vận tốc $v_0 = 16\text{ (m/s)}$ thì tăng tốc với gia tốc $a(t) = t^2 + 3t\text{ (m/s}^2\text{)}$. Tính quãng đường vật đi được trong $4$ giây đầu tiên kể từ lúc bắt đầu tăng tốc.*

**Lời giải.** Gọi $v(t)$ là vận tốc của chất điểm ở thời điểm $t$ thì $v(t)$ là một nguyên hàm của $a(t) = t^2 + 3t$. Vì $v(t) = \dfrac{t^3}{3} + \dfrac{3}{2}t^2 + C$ nên khi $t = 0$ thì $C = 16$, do đó $v(t) = \dfrac{t^3}{3} + \dfrac{3}{2}t^2 + 16$. Quãng đường vật đi được trong $4$ giây đầu tiên kể từ lúc bắt đầu tăng tốc là
$$S = \int_0^4 v(t)\,\mathrm{d}t = \int_0^4 \left(\frac{t^3}{3} + \frac{3}{2}t^2 + 16\right)\mathrm{d}t = \left.\left(\frac{t^4}{12} + \frac{t^3}{2} + 16t\right)\right|_0^4 = \frac{352}{3}\text{ (m)}.$$

**Khi đó có thể ra câu hỏi dạng thức 2 như sau:**
*Một chất điểm đang chuyển động với vận tốc $v_0 = 16\text{ (m/s)}$ thì tăng tốc với gia tốc $a(t) = t^2 + 3t\text{ (m/s}^2\text{)}$.*
- a) *Gọi $v(t)$ là vận tốc của chất điểm ở thời điểm $t$ thì $v(t)$ là một nguyên hàm của $a(t) = t^2 + 3t$.*
- b) *$v(t) = \dfrac{t^3}{3} + \dfrac{3}{2}t^2 + 10$.*
- c) *Vận tốc của vật tại thời điểm $t = 2\text{ (s)}$ là $70\text{ (m/s)}$.*
- d) *Quãng đường vật đi được trong $4$ giây đầu tiên kể từ lúc bắt đầu tăng tốc là $\dfrac{352}{3}\text{ (m)}$.*

**Thí dụ 5.** *Biểu diễn miền nghiệm của hệ bất phương trình*
$$\begin{cases} x \ge 0 \\ 5x - 4y \le 10 \\ 4x + 5y \le 10 \end{cases} \quad (*).$$

**Lời giải.** Đường thẳng $x = 0$ là trục $Oy$. Điểm $(1; 0)$ thỏa mãn điều kiện $x \ge 0$ nên miền nghiệm của bất phương trình $x \ge 0$ là nửa mặt phẳng bờ $Oy$ chứa điểm $(1; 0)$. Trong mặt phẳng tọa độ, ta vẽ đường thẳng $d_1: 5x - 4y - 10 = 0$, điểm $O(0; 0)$ thỏa mãn bất phương trình $5x - 4y \le 10$ nên miền nghiệm của bất phương trình $5x - 4y \le 10$ là nửa mặt phẳng bờ $d_1: 5x - 4y - 10 = 0$ chứa điểm $O(0; 0)$.

Trong mặt phẳng tọa độ, ta vẽ đường thẳng $d_2: 4x + 5y = 10$, điểm $O(0; 0)$ thỏa mãn bất phương trình $4x + 5y \le 10$ nên miền nghiệm của bất phương trình $4x + 5y \le 10$ là nửa mặt phẳng bờ $d_2: 4x + 5y - 10 = 0$ chứa điểm $O(0; 0)$.

Miền nghiệm của bất phương trình $(*)$ là tam giác $ABC$ được biểu diễn như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig03.svg' | relative_url }}" alt="Miền nghiệm hệ bất phương trình — Thí dụ 5 Cách 1">
</figure>

trong đó $A(0; 2)$, $C\left(0; -\dfrac{5}{2}\right)$ và $B\left(\dfrac{90}{41}; \dfrac{10}{41}\right)$.

**Khi đó có thể ra câu hỏi theo dạng thức 2 như sau:**
*Cho $x, y$ là các số thực thỏa mãn hệ bất phương trình $\begin{cases} x \ge 0 \\ 5x - 4y \le 10 \\ 4x + 5y \le 10 \end{cases}$ $(*)$.*
- a) *Miền nghiệm của bất phương trình $x \ge 0$ là nửa mặt phẳng bờ $Oy$ chứa điểm $(1; 0)$.*
- b) *Miền nghiệm của bất phương trình $5x - 4y \le 10$ là nửa mặt phẳng bờ $d_1: 5x - 4y - 10 = 0$ không chứa điểm $O(0; 0)$.*
- c) *Miền nghiệm của bất phương trình $4x + 5y \le 10$ là nửa mặt phẳng bờ $d_2: 4x + 5y - 10 = 0$ chứa điểm $O(0; 0)$.*
- d) *Miền nghiệm của hệ bất phương trình $(*)$ là một tam giác với tọa độ ba đỉnh lần lượt là $\left(0; \dfrac{5}{2}\right), (0; -2)$ và $\left(\dfrac{90}{41}; \dfrac{10}{41}\right)$.*

**Thí dụ 6.** *Cho hàm số $y = f(x) = \dfrac{2x^2 + mx + m}{x + 1}$. Tìm $m$ để qua điểm $A(0; 1)$ không có đường thẳng nào là tiếp tuyến của đồ thị hàm số đã cho.*

**Lời giải.** Với mọi $x \ne -1$: $f'(x) = \dfrac{2x^2 + 4x}{(x + 1)^2}$.
Đường thẳng $(d)$ qua $A(0; 1)$ hệ số góc $k$ có phương trình $y = kx + 1$. $(d)$ không tiếp xúc với đồ thị hàm số đã cho khi hệ
$$\begin{cases} \dfrac{2x^2 + mx + m}{x + 1} = kx + 1 & (1) \\ \dfrac{2x^2 + 4x}{(x + 1)^2} = k & (2) \end{cases}$$
vô nghiệm. Thay $(2)$ vào $(1)$ ta có:
$$(m - 3)x^2 + 2(m - 1)x + m - 1 = 0 \quad (3).$$
Dễ thấy $m = 3$ phương trình $(3)$ có nghiệm $x = \dfrac{-1}{2} \Rightarrow m = 3$ bị loại.
Xét $m \ne 3$, $(d)$ không tiếp xúc với đồ thị hàm số đã cho khi và chỉ khi phương trình $(3)$ vô nghiệm hoặc $(3)$ có nghiệm kép $x = -1$
$$\Leftrightarrow \left[\begin{array}{l} \Delta' = (m - 1)^2 - (m - 1)(m - 3) < 0 \\ \begin{cases} \Delta' = 0 \\ m - 3 - 2(m - 1) + m - 1 = 0 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m - 1 < 0 \\ \begin{cases} \Delta' = 2(m - 1) = 0 \\ -2 = 0 \end{cases} \end{array}\right. \Leftrightarrow m < 1.$$

**Khi đó có thể ra câu hỏi theo dạng thức 2 như sau:**
*Cho hàm số $y = f(x) = \dfrac{2x^2 + mx + m}{x + 1}$. Khi đó*
- a) *$\forall x \ne -1: f'(x) = \dfrac{2x^2 - 4x}{(x + 1)^2}$.*
- b) *$f'(1) = \dfrac{3}{2}$.*
- c) *Đường thẳng qua điểm $A(0; 1)$ hệ số góc $k$ có phương trình là $y = kx + 1$.*
- d) *Qua điểm $A(0; 1)$ không có đường thẳng nào là tiếp tuyến của đồ thị hàm số đã cho khi $m > 1$.*

### Cách 2: Bắt đầu từ một bối cảnh, hỏi 4 khía cạnh khác nhau từ bối cảnh đó

- *Bắt đầu từ mô hình hình không gian như hình chóp, hình lăng trụ, hình lập phương,... ta có thể xây dựng câu hỏi dạng thức 2 như sau:*

**Thí dụ 1.** *Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình thoi tâm $O$ cạnh $a$, góc $\widehat{ABC} = 60^\circ$. Tam giác $SAC$ đều, tam giác $SBD$ cân tại $S$. Khi đó:*
- a) *$(SAC) \perp (ABCD)$.*
- b) *$((SBD), (ABCD)) = 60^\circ$.*
- c) *$SO = \dfrac{a\sqrt{3}}{3}$.*
- d) *$((SCD), (ABCD)) \approx 60{,}43^\circ$.*

**Kết quả.** a) Đúng; b) Sai; c) Sai; d) Sai.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig04.svg' | relative_url }}" alt="Hình chóp S.ABCD — Thí dụ 1 Cách 2">
</figure>

Tam giác $SAC$ đều có $O$ là trung điểm $AC$ nên $SO \perp AC$ $(1)$. Tam giác $SBD$ cân tại $S$ có $O$ là trung điểm $BD$ nên $SO \perp BD$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $SO \perp (ABCD)$.
Mặt khác $SO$ chứa trong hai mặt phẳng $(SAC), (SBD)$ nên $(SAC) \perp (ABCD)$, $(SBD) \perp (ABCD)$.

Các tam giác $ABC, ACD$ lần lượt cân tại $B$ và $D$, mà $\widehat{ABC} = \widehat{ADC} = 60^\circ$ nên hai tam giác $ABC, ACD$ đều cạnh $a$. Kẻ đường cao $OM$ của tam giác $OCD$. Ta có:
$$\begin{cases} CD \perp OM \\ CD \perp SO \end{cases} \Rightarrow CD \perp (SOM) \Rightarrow CD \perp SM.$$
Khi đó:
$$\begin{cases} (SCD) \cap (ABCD) = CD \\ OM \perp CD, \; SM \perp CD \\ OM \subset (ABCD), \; SM \subset (SCD) \end{cases} \Rightarrow ((SCD), (ABCD)) = (SM, OM) = \widehat{SMO}.$$
Tam giác $SAC$ đều nên $SO = \dfrac{AC\sqrt{3}}{2} = \dfrac{a\sqrt{3}}{2}$.
Ta có: $OC = \dfrac{AC}{2} = \dfrac{a}{2}, \; OD = \dfrac{a\sqrt{3}}{2}$. Tam giác $OCD$ vuông tại $O$, đường cao $OM$ nên
$$\frac{1}{OM^2} = \frac{1}{OC^2} + \frac{1}{OD^2} \Rightarrow OM = \frac{OC \cdot OD}{\sqrt{OC^2 + OD^2}} = \frac{a\sqrt{3}}{4}.$$
Tam giác $SOM$ vuông tại $O$ có:
$$\tan\widehat{SMO} = \frac{SO}{OM} = \frac{\dfrac{a\sqrt{3}}{2}}{\dfrac{a\sqrt{3}}{4}} = 2 \Rightarrow \widehat{SMO} \approx 63{,}43^\circ.$$
Vậy $((SCD), (ABCD)) = \widehat{SMO} \approx 63{,}43^\circ$.

**Thí dụ 2.** *Cho hình lập phương $ABCD.A'B'C'D'$. Gọi $O$ là tâm của mặt $ABCD$. Gọi $M$ là trọng tâm $\triangle BCD$. Lấy $N$ trên đoạn $C'D$ sao cho $C'N = xC'D$. Khi đó:*
- a) *$\overrightarrow{AB} = \overrightarrow{D'C'}$.*
- b) *$\overrightarrow{BA} + \overrightarrow{BC} + \overrightarrow{BB'} = \overrightarrow{BC'}$.*
- c) *$\overrightarrow{BD} + \overrightarrow{AC} = \overrightarrow{BC}$.*
- d) *Nếu $MN \parallel BD'$ thì $x = \dfrac{2}{3}$.*

**Kết quả.** a) Đúng; b) Sai; c) Sai; d) Đúng.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig05.svg' | relative_url }}" alt="Hình lập phương ABCD.A'B'C'D' — Thí dụ 2 Cách 2">
</figure>

a) Theo tính chất hình hộp ta có $\overrightarrow{AB} = \overrightarrow{D'C'}$.
b) Áp dụng quy tắc hình bình hành ta có: $\overrightarrow{BA} + \overrightarrow{BC} = \overrightarrow{BD}$.
Suy ra: $\overrightarrow{BA} + \overrightarrow{BC} + \overrightarrow{BB'} = \overrightarrow{BD} + \overrightarrow{DD'} = \overrightarrow{BD'}$.
c) Ta có: $\overrightarrow{BD} + \overrightarrow{AC} = 2\overrightarrow{OD} + 2\overrightarrow{AO} = 2\overrightarrow{AD} = 2\overrightarrow{BC} \ne \overrightarrow{BC}$.
d) Gọi $E$ là trung điểm của $DD'$. Nối $C'D$ cắt $CE$ tại $N' \Rightarrow N'$ là trọng tâm của tam giác $CDD'$.
Ta có $OE$ là đường trung bình của tam giác $BDD'$ suy ra $OE \parallel BD'$.
Mặt khác $\dfrac{CN'}{CE} = \dfrac{CM}{CO}$ nên $MN' \parallel OE$ suy ra $MN' \parallel BD'$. Theo bài ra, ta có $MN \parallel BD' \Rightarrow N \equiv N'$. Vì $N, N' \in C'D \Rightarrow C'N = \dfrac{2}{3}C'D \Rightarrow x = \dfrac{2}{3}$.

**Thí dụ 3.** *Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = a, AD = b, AA' = c$. Khi đó:*
- a) *$AB \perp (ADD'A')$.*
- b) *Khoảng cách từ điểm $A$ đến đường thẳng $BD'$ bằng $\dfrac{\sqrt{b^2 + c^2}}{\sqrt{a^2 + b^2 + c^2}}$.*
- c) *Gọi $I, J$ theo thứ tự là tâm của các hình chữ nhật $ADD'A', BCC'B'$. Khi đó $IJ$ là đường vuông góc chung của hai đường thẳng $AD'$ và $B'C$.*
- d) *Khoảng cách hai đường thẳng $AD'$ và $B'C$ bằng $2a$.*

**Kết quả.** a) Đúng; b) Sai; c) Đúng; d) Sai.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig06.svg' | relative_url }}" alt="Hình hộp chữ nhật ABCD.A'B'C'D' — Thí dụ 3 Cách 2">
</figure>

Kẻ đường cao $AH$ trong tam giác $ABD'$, suy ra $d(A, BD') = AH$.
Vì $ABCD.A'B'C'D'$ là hình hộp chữ nhật nên $AB \perp (ADD'A')$, suy ra $AB \perp AD'$ hay tam giác $ABD'$ vuông tại $A$. Tam giác $ADD'$ vuông tại $D$ có: $AD' = \sqrt{AD^2 + DD'^2} = \sqrt{b^2 + c^2}$.
Tam giác $ABD'$ vuông tại $A$ có đường cao $AH$ nên
$$\frac{1}{AH^2} = \frac{1}{AB^2} + \frac{1}{AD'^2} \Rightarrow AH = \frac{AB \cdot AD'}{\sqrt{AB^2 + AD'^2}} = \frac{a\sqrt{b^2 + c^2}}{\sqrt{a^2 + b^2 + c^2}}.$$
Vậy $d(A, BD') = \dfrac{a\sqrt{b^2 + c^2}}{\sqrt{a^2 + b^2 + c^2}}$.

Vì $ABCD.A'B'C'D'$ là hình hộp chữ nhật nên $\begin{cases} AB \parallel C'D' \\ AB = C'D' \end{cases} \Rightarrow ABC'D'$ là hình bình hành.
Dễ thấy $I, J$ lần lượt là trung điểm của $AD'$ và $BC'$ suy ra $IJ$ là đường trung bình của hình bình hành $ABC'D' \Rightarrow IJ \parallel AB$, mà $AB \perp AD'$ nên $IJ \perp AD'$ $(1)$. Ta có:
$$AB \perp (BCC'B') \Rightarrow AB \perp B'C \Rightarrow IJ \perp B'C \quad (2).$$
Ta thấy $IJ$ cắt cả hai đường thẳng $AD', B'C$ $(3)$. Từ $(1), (2), (3)$ suy ra $IJ$ là đường vuông góc chung của hai đường thẳng $AD'$ và $B'C$. Ta có $IJ = AB = a$.

- *Từ bối cảnh là các đồ thị hàm số hoặc bảng biến thiên của hàm số, ta cũng có thể xây dựng được các câu hỏi dạng thức 2.*

**Thí dụ 4.** *Cho hàm số $y = f(x)$. Đồ thị hàm số $y = f'(x)$ như hình vẽ sau:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig07.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) — Thí dụ 4 Cách 2">
</figure>

*Các mệnh đề sau đúng hay sai?*
- a) *Hàm số $f(x)$ đồng biến trên khoảng $(1; 3)$.*
- b) *$f(2) > f\left(\dfrac{5}{2}\right)$.*
- c) *$f(5) < f(6)$.*
- d) *Hàm số $g(x) = f(\lvert 4 - 2x \rvert)$ nghịch biến trên khoảng $\left(\dfrac{1}{2}; \dfrac{3}{2}\right)$.*

**Kết quả.** a) Đúng; b) Sai; c) Sai; d) Đúng.

**Lời giải.** Dựa vào đồ thị ta có:

| $x$ | $-\infty$ | | $-2$ | | $1$ | | $3$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ | |

a) Hàm số $f(x)$ đồng biến trên khoảng $(1; 3)$ là mệnh đề đúng.
b) Hàm số $f(x)$ đồng biến trên khoảng $(1; 3)$ nên $2 < \dfrac{5}{2} \Rightarrow f(2) < f\left(\dfrac{5}{2}\right)$. Do đó $f(2) > f\left(\dfrac{5}{2}\right)$ là mệnh đề sai.
c) Hàm số $f(x)$ nghịch biến trên khoảng $(3; +\infty)$ nên $5 < 6 \Rightarrow f(5) < f(6)$ là mệnh đề sai.
d) Với $x \le 2$ thì $g(x) = f(4 - 2x)$. Ta có:
$$g'(x) = -2f'(4 - 2x); \quad g'(x) < 0 \Leftrightarrow f'(4 - 2x) > 0 \Leftrightarrow \left[\begin{array}{l} 4 - 2x < -2 \\ 1 < 4 - 2x < 3 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x > 3 \\ \dfrac{1}{2} < x < \dfrac{3}{2} \end{array}\right..$$
Đối chiếu với điều kiện $x \le 2$ ta được $g(x)$ nghịch biến trên $\left(\dfrac{1}{2}; \dfrac{3}{2}\right)$ là mệnh đề đúng.

**Thí dụ 5.** *Cho hàm số $y = f(x)$ có bảng biến thiên như sau:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art05-fig08.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 5 — Cách 2">
</figure>

*Các mệnh đề sau đúng hay sai?*
- a) *Hàm số đã cho đạt cực tiểu tại $x = -1$ và đạt cực đại tại $x = 1$.*
- b) *Hàm số đã cho có hai điểm cực trị.*
- c) *Giá trị cực đại của hàm số đã cho bằng $-2$.*
- d) *Khoảng cách từ điểm cực đại của đồ thị hàm số đã cho đến gốc tọa độ $O$ bằng $5$.*

**Kết quả.** a) Sai; b) Đúng; c) Sai; d) Sai.

**Lời giải.**
a) Từ bảng biến thiên ta có: hàm số đã cho đạt cực đại tại $x = -1$ và đạt cực tiểu tại $x = 1$. Suy ra mệnh đề sai.
b) Từ bảng biến thiên ta có hàm số đã cho có hai điểm cực trị, mệnh đề đúng.
c) Giá trị cực đại của hàm số đã cho bằng $2$, suy ra mệnh đề sai.
d) Khoảng cách từ điểm cực đại $M(-1; 2)$ của đồ thị hàm số đã cho đến gốc tọa độ $O$ bằng $OM = \sqrt{2^2 + 1^2} = \sqrt{5}$. Suy ra mệnh đề sai.

- *Bắt đầu từ một tình huống thực tế trong bài toán thống kê, xác suất khi đó có thể hỏi 4 khía cạnh khác nhau từ tình huống đó.*

**Thí dụ 6.** *Khảo sát thời gian xem điện thoại trong một ngày của một số học sinh khối 12 thu được mẫu số liệu ghép nhóm sau:*

| Thời gian (phút) | $[0; 20)$ | $[20; 40)$ | $[40; 60)$ | $[60; 80)$ | $[80; 100)$ |
|---|---:|---:|---:|---:|---:|
| Số học sinh | 4 | 8 | 12 | 10 | 8 |

- a) *Tổng số học sinh được khảo sát là $42$.*
- b) *Mốt của mẫu số liệu lớn hơn $54$.*
- c) *Khoảng tứ phân vị của mẫu số liệu lớn hơn $38$.*
- d) *Phương sai của mẫu số liệu nhỏ hơn $610$.*

**Kết quả.** a) Đúng; b) Sai; c) Đúng; d) Đúng.

**Lời giải.**
a) Tổng số học sinh được khảo sát là: $n = 4 + 8 + 12 + 10 + 8 = 42$.
b) Nhóm có tần số lớn nhất là $[40; 60)$. Mốt của mẫu số liệu là
$$M_0 = 40 + \frac{12 - 8}{(12 - 8) + (12 - 10)} \cdot (60 - 40) \approx 53{,}3.$$
c) Gọi $x_1, x_2, \dots, x_{42}$ là thời gian xem điện thoại trong ngày của $42$ học sinh khối 12 và giả sử dãy này đã sắp xếp theo thứ tự tăng dần.
Khi đó tứ phân vị thứ nhất $Q_1$ là trung vị của dãy $x_1, x_2, \dots, x_{21}$ nên $Q_1 = x_{11}$. Do đó $Q_1$ thuộc nhóm $[20; 40)$.
Tứ phân vị thứ ba $Q_3$ là trung vị của dãy $x_{22}, x_{23}, \dots, x_{42}$ nên $Q_3 = x_{32}$. Do đó $Q_3$ thuộc nhóm $[60; 80)$.
Suy ra:
$$Q_1 = 20 + \frac{\dfrac{42}{4} - 4}{8} \cdot (40 - 20) = 36{,}25, \qquad Q_3 = 60 + \frac{\dfrac{3 \cdot 42}{4} - 24}{10} \cdot (80 - 60) = 75.$$
Khoảng tứ phân vị của mẫu số liệu là: $\Delta Q = Q_3 - Q_1 = 75 - 36{,}25 = 38{,}75$.
d) Số trung bình của mẫu số liệu là:
$$\bar{x} = \frac{4 \cdot 10 + 8 \cdot 30 + 12 \cdot 50 + 10 \cdot 70 + 8 \cdot 90}{42} \approx 54{,}76.$$
Phương sai của mẫu số liệu là:
$$s^2 = \frac{4\cdot(10 - 54{,}76)^2 + 8\cdot(30 - 54{,}76)^2 + 12\cdot(50 - 54{,}76)^2 + 10\cdot(70 - 54{,}76)^2 + 8\cdot(90 - 54{,}76)^2}{42} \approx 605{,}9.$$

**Thí dụ 7.** *Lớp 12A có $30$ học sinh, trong đó có $17$ bạn nữ còn lại là nam. Có $3$ bạn tên Hiền, trong đó có $1$ bạn nữ và $2$ bạn nam. Thầy giáo gọi ngẫu nhiên $1$ bạn lên bảng.*
- a) *Xác suất để gọi một bạn tên Hiền là $\dfrac{1}{10}$.*
- b) *Xác suất để có tên Hiền, với điều kiện bạn đó giới tính nữ là $\dfrac{3}{17}$.*
- c) *Xác suất để có tên Hiền, với điều kiện bạn đó giới tính nam là $\dfrac{2}{13}$.*
- d) *Nếu thầy giáo gọi một bạn tên Hiền lên bảng thì xác suất để bạn đó mang giới tính nữ là $\dfrac{3}{17}$.*

**Kết quả.** a) Đúng; b) Sai; c) Đúng; d) Sai.

**Lời giải.** Gọi $A$ là biến cố "Học sinh được gọi lên bảng tên là Hiền", gọi $B$ là biến cố "Học sinh được chọn mang giới tính nữ".
a) Xác suất để thầy giáo gọi một bạn tên Hiền lên bảng là $P(A) = \dfrac{3}{30} = \dfrac{1}{10}$.
b) Xác suất để thầy giáo gọi bạn đó lên bảng có tên Hiền, nhưng với điều kiện bạn đó nữ là $P(A \mid B)$. Ta có $P(B) = \dfrac{17}{30}, \; P(A \cap B) = \dfrac{1}{30}$, do đó:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{\dfrac{1}{30}}{\dfrac{17}{30}} = \frac{1}{17}.$$
c) Gọi $C$ là biến cố "Học sinh được chọn mang giới tính nam". Xác suất thầy giáo gọi bạn đó lên bảng có tên Hiền, với điều kiện bạn đó nam là $P(A \mid C)$. Ta có $P(C) = \dfrac{13}{30}, \; P(A \cap C) = \dfrac{2}{30}$. Do đó:
$$P(A \mid C) = \frac{P(A \cap C)}{P(C)} = \frac{\dfrac{2}{30}}{\dfrac{13}{30}} = \frac{2}{13}.$$
d) Nếu thầy giáo gọi $1$ bạn có tên là Hiền lên bảng thì xác suất để bạn đó là bạn nữ là $P(B \mid A)$. Ta có:
$$P(B \mid A) = \frac{P(A \cap B)}{P(A)} = \frac{\dfrac{1}{30}}{\dfrac{3}{30}} = \frac{1}{3}.$$
