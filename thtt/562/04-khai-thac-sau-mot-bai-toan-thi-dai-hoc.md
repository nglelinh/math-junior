---
layout: thtt_article
title: "Khai thác sâu một bài toán thi đại học"
slug: "04-khai-thac-sau-mot-bai-toan-thi-dai-hoc"
section: "Diễn đàn dạy học toán"
author: "Lý Chí Hưởng (Trường THPT Dương Quảng Hàm, Văn Giang, Hưng Yên)"
issue: 562
month: 4
year: 2024
magazine_pages: "13–16"
lang: vi
permalink: /thtt/562/04-khai-thac-sau-mot-bai-toan-thi-dai-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Chương trình giáo dục phổ thông 2018 môn Toán đã nhấn mạnh đến vấn đề phát triển năng lực tư duy cho học sinh, đặc biệt là tư duy sáng tạo toán học. Trong bài viết này tôi xin khai thác một bài toán thi tuyển sinh vào Đại học với những cách giải khác nhau, đồng thời đề xuất hướng giải cho một số bài toán khác. Hy vọng rằng bài viết sẽ giúp cho các em hứng thú học tập hơn với bộ môn Toán.

Trong đề thi Đại học khối B năm 2007 có bài toán sau:

**Bài toán 1.** *Trong mặt phẳng tọa độ $Oxy$ cho hai đường thẳng $d: x + y - 2 = 0$; $d': x + y - 8 = 0$ và điểm $A(2; 2)$. Tìm trên đường thẳng $d$ điểm $B$ và trên đường thẳng $d'$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.*

Đứng trước bài toán trên học sinh (HS) thường đưa ra hướng giải như sau.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-b1-c1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 Cách 1">
</figure>

**Cách 1.** Gọi $B(b; 2 - b)$; $C(c; 8 - c)$ lần lượt là các điểm thuộc $d$ và $d'$. Để tam giác $ABC$ vuông cân tại $A$ ta có hệ:
$$\begin{cases} AB = AC \\ \overrightarrow{AB} \cdot \overrightarrow{AC} = 0. \end{cases}$$
Ta có: $\overrightarrow{AB} = (b - 2; -b),\; \overrightarrow{AC} = (c - 2; 6 - c)$. Hệ trở thành:
$$\begin{cases} (b - 2)^2 + b^2 = (c - 2)^2 + (6 - c)^2 \\ (b - 2)(c - 2) - b(6 - c) = 0 \end{cases} \quad (1).$$

Đến đây thì HS gặp khó khăn trong việc giải hệ $(1)$. Trong khi dạy bài này, tôi động viên và hướng dẫn các em hai hướng giải như sau:

*Hướng 1: Đặt ẩn phụ đưa về hệ đẳng cấp đã biết cách giải.*
Ta biến đổi hệ $(1)$ thành:
$$\begin{cases} b^2 - 2b + 2 = c^2 - 8c + 20 \\ bc - 4b - c + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} (b - 1)^2 - (c - 4)^2 = 3 \\ bc - 4b - c + 2 = 0 \end{cases} \quad (2).$$
Đặt $\begin{cases} b - 1 = x \\ c - 4 = y \end{cases} \Rightarrow \begin{cases} b = x + 1 \\ c = y + 4 \end{cases}$ thay vào hệ $(2)$ ta được:
$$\begin{cases} x^2 - y^2 = 3 \\ xy = 2. \end{cases}$$
Đến đây ta được hệ đẳng cấp bậc $2$ đã biết cách giải.

*Hướng 2: Sử dụng số phức.*
Ta biến đổi hệ $(1)$ thành:
$$\begin{cases} b^2 - c^2 - 2b + 8c - 18 = 0 \\ 2bc - 8b - 2c + 4 = 0 \end{cases}$$
$$\Leftrightarrow (b^2 - c^2 - 2b + 8c - 18) + (2bc - 8b - 2c + 4)i = 0$$
$$\Leftrightarrow (b^2 + 2bci - c^2) - 2(b + ci) - 8(bi - c) - 18 + 4i = 0$$
$$\Leftrightarrow (b + ci)^2 - 2(1 + 4i)(b + ci) - 18 + 4i = 0.$$
Đến đây ta được phương trình bậc $2$ trong tập số phức các em dễ dàng tìm được nghiệm là:
$$\left[\begin{array}{l} b + ci = 3 + 5i \\ b + ci = -1 + 3i \end{array}\right.$$
và có điểm $B(3; -1),\; C(5; 3)$ hoặc $B(-1; 3),\; C(3; 5)$.

Không dừng lại ở cách 1, tôi hướng dẫn HS làm cách khác.

**Cách 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-b1-c2.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 Cách 2">
</figure>

Gọi $H, K$ lần lượt là hình chiếu vuông góc của $A$ trên $d$ và $d'$, ta dễ dàng chứng minh được hai tam giác $AHB$ và tam giác $CKA$ bằng nhau khi tam giác $ABC$ vuông cân tại $A$. Ta có hệ:
$$\begin{cases} AK = BH \\ CK = AH. \end{cases}$$
Để tìm tọa độ của $H$ và $K$ ta lập phương trình đường thẳng đi qua $A$ và vuông góc với $d$ (cần chú ý rằng $d$ và $d'$ song song). Đường thẳng đó cắt $d$ và $d'$ tại $H$ và $K \Rightarrow$ PT đường thẳng này là $x - y = 0$.
Ta có: $H(1; 1),\; K(4; 4),\; B(b; 2 - b),\; C(c; 8 - c)$,
$$AH^2 = 2,\; CK^2 = 2(c - 4)^2,\; AK^2 = 8,\; BH^2 = 2(b - 1)^2.$$
Hệ trở thành: $\begin{cases} (b - 1)^2 = 4 \\ (c - 4)^2 = 1. \end{cases}$ Hệ này được giải dễ dàng, tuy nhiên ta phải thử lại và kết luận.

Tam giác $ABC$ vuông cân tại $A$ khiến cho chúng ta nghĩ đến phép quay tâm $A$ góc quay $\pm 90^\circ$. Do đó tôi hướng dẫn học sinh làm cách 3.

**Cách 3.** Giả sử ta có tam giác $ABC$ vuông cân tại $A$ thỏa mãn đề bài, vậy điểm $B$ là ảnh của điểm $C$ qua phép quay tâm $A$ góc quay $90^\circ$. Ta dựng $d''$ là ảnh của $d'$ qua phép quay tâm $A$ góc quay $90^\circ$. Giao điểm của $d$ và $d''$ chính là điểm $B$. Có điểm $B$ ta dễ dàng tìm được điểm $C$. Cụ thể:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-b1-c3.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 Cách 3">
</figure>

Tính khoảng cách từ $A$ đến $d'$: $d(A; d') = 2\sqrt{2}$.
Đường tròn tâm $A$ bán kính $R = 2\sqrt{2}$ có phương trình là: $(x - 2)^2 + (y - 2)^2 = 8$.
Đường thẳng $d''$ là tiếp tuyến của đường tròn và vuông góc với $d'$. Ta có $d''$ có dạng: $x - y + c = 0$.
Do $d''$ là tiếp tuyến của đường tròn:
$$d(A; d'') = R \Leftrightarrow \frac{|2 - 2 + c|}{\sqrt{2}} = 2\sqrt{2} \Leftrightarrow c = \pm 4.$$

- **Trường hợp 1.** $d''$ có phương trình $x - y + 4 = 0$, ta có điểm $B(-1; 3)$ là giao điểm của $d$ và $d''$. Gọi $C(c; 8 - c)$, ta có $\overrightarrow{AC} = (c - 2; 6 - c),\; \overrightarrow{AB} = (-3; 1)$. Mà tam giác $ABC$ vuông tại $A$ nên $\overrightarrow{AB} \cdot \overrightarrow{AC} = 0 \Leftrightarrow -3(c - 2) + 1(6 - c) = 0 \Leftrightarrow c = 3$. Vậy điểm $C(3; 5)$.
- **Trường hợp 2.** $d''$ có phương trình $x - y - 4 = 0$, ta có điểm $B(3; -1)$ là giao điểm của $d$ và $d''$. Gọi $C(c; 8 - c)$, ta có $\overrightarrow{AC} = (c - 2; 6 - c),\; \overrightarrow{AB} = (1; -3)$. Mà tam giác $ABC$ vuông tại $A$ nên $\overrightarrow{AB} \cdot \overrightarrow{AC} = 0 \Leftrightarrow 1(c - 2) - 3(6 - c) = 0 \Leftrightarrow c = 5$. Vậy điểm $C(5; 3)$.

Chưa thỏa mãn với $3$ cách trên tôi động viên các em tiếp tục tìm tòi ra cách giải 4. Đây là cách giải mà theo tôi là khá hay, với cách giải này bài toán trên có thể mở rộng thành nhiều bài toán thú vị và một số bài nếu không làm theo cách này gần như bế tắc.

**Cách 4.** Qua $A$ kẻ đường thẳng $y = 2$ song song với trục hoành. Giả sử có tam giác $ABC$ vuông cân tại $A$ thỏa mãn đề bài. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $B, C$ trên đường thẳng $y = 2$. Dễ dàng chứng minh được $\triangle AHB = \triangle CKA$. Ta có hệ: $\begin{cases} AK = BH \\ CK = AH. \end{cases}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-b1-c4.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 Cách 4">
</figure>

Mà $A(2; 2),\; B(b; 2 - b),\; C(c; 8 - c),\; H(b; 2),\; K(c; 2)$ nên:
$$AK^2 = (c - 2)^2,\; BH^2 = b^2,\; CK^2 = (c - 6)^2,\; AH^2 = (b - 2)^2.$$
Hệ trở thành:
$$\begin{cases} (c - 2)^2 = b^2 \\ (c - 6)^2 = (b - 2)^2. \end{cases}$$
Hệ này được giải dễ dàng, tuy nhiên ta phải thử lại và kết luận.

Tiếp tục đào sâu suy nghĩ tôi nhận thấy giả thiết $2$ đường thẳng $d$ và $d'$ song song với nhau rất đặc biệt, gợi ý cho tôi ra được các bài toán tương tự một cách dễ dàng và thành công ngay trong tất cả các lời giải của $4$ cách làm trên.

Nhưng nếu thay đổi giả thiết cho hai đường thẳng $d$ và $d'$ cắt nhau (không vuông góc) thì cách 1 mà đa số học sinh suy nghĩ và làm theo thì gặp rất nhiều khó khăn trong việc giải hệ phương trình. Và tất nhiên khi đó không thể có cách làm số 2. Cách 3 và cách 4 thì vẫn còn nguyên giá trị. Sau đây là bài toán số 2.

**Bài toán 2.** *Trong mặt phẳng tọa độ $Oxy$ cho đường thẳng $d$ có phương trình $x - y = 0$ và điểm $A(2; 1)$. Tìm trên đường thẳng $d$ điểm $B$, trên trục hoành điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.*

Khi đưa bài tập này cho học sinh đa số các em suy nghĩ và làm theo cách 1. Và tôi cũng mất rất nhiều thời gian vào phương án này vì thách thức đặt ra là giải hệ phương trình. Tất nhiên sử dụng phương pháp thế đưa về phương trình bậc 4 có hai nghiệm hữu tỉ cũng đi tới kết quả.

**Cách khác.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-b2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2">
</figure>

Qua $A$ kẻ đường thẳng song song với trục hoành có phương trình là $y = 1$. Giả sử có tam giác $ABC$ vuông cân tại $A$ thỏa mãn đề bài. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $B, C$ trên đường thẳng $y = 1$. Dễ dàng chứng minh được $\triangle AHB = \triangle CKA$.
Ta có hệ $\begin{cases} AK = BH \\ CK = AH. \end{cases}$ Mà $A(2; 1),\; B(b; b),\; C(c; 0),\; H(b; 1),\; K(c; 1)$ nên:
$$AK^2 = (c - 2)^2,\; BH^2 = (b - 1)^2,\; CK^2 = 1,\; AH^2 = (b - 2)^2.$$
Hệ trở thành:
$$\begin{cases} (c - 2)^2 = (b - 1)^2 \\ 1 = (b - 2)^2. \end{cases}$$
Hệ này được giải dễ dàng, tuy nhiên ta phải thử lại và kết luận.

Bây giờ nếu $d$ và $d'$ là hai nhánh của một đồ thị "cong", chẳng hạn hai nhánh của đồ thị hàm phân thức bậc 1 trên bậc 1 thì kết quả bài toán 1 như thế nào! Chúng ta sang bài toán số 3.

**Bài toán 3.** *Cho điểm $A(2; 1)$, tìm trên hai nhánh đồ thị hàm số $y = \dfrac{2x + 1}{x - 1}$ các điểm $B, C$ sao cho tam giác $ABC$ vuông cân tại $A$.*

**Nhận xét.** Đây là một câu hỏi phụ cho bài khảo sát hàm số tương đối khó, đa số học sinh làm theo cách 1 và gặp nhiều khó khăn trong khi giải hệ phương trình. Hướng giải sử dụng phép quay tâm $A$ với góc quay $\pm 90^\circ$ cũng không gặp thuận lợi. Tuy nhiên cách giải 4 vẫn còn nguyên giá trị.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-04-b3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3">
</figure>

Qua $A$ kẻ đường thẳng song song với trục hoành có phương trình là $y = 1$. Giả sử có tam giác $ABC$ vuông cân tại $A$ thỏa mãn đề bài. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $B, C$ trên đường thẳng $y = 1$.
Dễ dàng chứng minh được $\triangle AHB = \triangle CKA$. Ta có hệ $\begin{cases} AK = BH \\ CK = AH \end{cases}$ và
$$A(2; 1),\; B\left(b; \frac{2b + 1}{b - 1}\right),\; C\left(c; \frac{2c + 1}{c - 1}\right),\; H(b; 1),\; K(c; 1).$$
Hệ trở thành:
$$\begin{cases} (c - 2)^2 = \left(\dfrac{b + 2}{b - 1}\right)^2 \\[8pt] \left(\dfrac{c + 2}{c - 1}\right)^2 = (b - 2)^2. \end{cases}$$
Giải hệ phương trình trên ta được $2$ điểm cần tìm là $(2; 5)$ và $(-2; 1)$.

*Chú ý.* Do vai trò của $B, C$ như nhau và thuộc hai nhánh đồ thị hàm số do đó chúng ta có thể giả sử $b > 1$ và $c < 1$ để kiểm tra điều kiện.

### Bài tập tham khảo

- **Bài 1.** Trong mặt phẳng tọa độ cho hai đường thẳng $d: x + y + 1 = 0,\; d': x + y + 5 = 0$ và điểm $A(1; 1)$. Tìm trên đường thẳng $d$ điểm $B$, trên đường thẳng $d'$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 2.** Trong mặt phẳng tọa độ cho hai đường thẳng $d: 2x + y + 1 = 0,\; d': 2x + y + 5 = 0$ và điểm $A(2; 1)$. Tìm trên đường thẳng $d$ điểm $B$, trên đường thẳng $d'$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 3.** Trong mặt phẳng tọa độ cho hai đường thẳng $d: x + y + 1 = 0,\; d': x + y + 5 = 0$ và điểm $A(2; 3)$. Tìm trên đường thẳng $d$ điểm $B$, trên đường thẳng $d'$ điểm $C$ sao cho tam giác $ABC$ đều.
- **Bài 4.** Trong mặt phẳng tọa độ cho hai đường thẳng $d: 2x + y + 1 = 0,\; d': x + y + 5 = 0$ và điểm $A(1; 2)$. Tìm trên đường thẳng $d$ điểm $B$, trên đường thẳng $d'$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 5.** Trong mặt phẳng tọa độ cho hai đường thẳng $d: x + y + 1 = 0,\; d': x - 2y + 5 = 0$ và điểm $A(3; 1)$. Tìm trên đường thẳng $d$ điểm $B$, trên đường thẳng $d'$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 6.** Cho đồ thị hàm số $(H): y = \dfrac{x - 1}{x + 1}$ và đường thẳng $d: x + y - 5 = 0$, điểm $A(2; 2)$. Tìm trên đường thẳng $d$ điểm $B$, trên đồ thị hàm số $(H)$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 7.** Cho đồ thị hàm số $(H): y = \dfrac{2x - 1}{x + 1}$ và đường thẳng $d: x + y - 5 = 0$, điểm $A(2; 1)$. Tìm trên đường thẳng $d$ điểm $B$, trên đồ thị hàm số $(H)$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 8.** Cho đồ thị hàm số $(H): y = \dfrac{2x - 1}{x - 1}$ và đường thẳng $d: x - y + 1 = 0$, điểm $A(2; 1)$. Tìm trên đường thẳng $d$ điểm $B$, trên đồ thị hàm số $(H)$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 9.** Cho đồ thị hàm số $(H): y = \dfrac{x - 1}{x + 1}$ và đường thẳng $d: x + y - 5 = 0$, điểm $A(2; 2)$. Tìm trên đường thẳng $d$ điểm $B$, trên đồ thị hàm số $(H)$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
- **Bài 10.** Cho đường thẳng $d: 2x + y - 1 = 0$ và parabol $(P): y = x^2$, điểm $A(1; 2)$. Tìm trên đường thẳng $d$ điểm $B$, trên parabol $(P)$ điểm $C$ sao cho tam giác $ABC$ vuông cân tại $A$.
