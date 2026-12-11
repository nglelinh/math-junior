---
layout: thtt_article
title: "Khai thác tính chất đối xứng trong hình học phẳng để giải toán"
slug: "04-khai-thac-tinh-chat-doi-xung-trong-hinh-hoc-phang"
section: "Diễn đàn dạy học toán"
author: "Trần Văn Đức (GV THPT Cẩm Bình, Cẩm Xuyên, Hà Tĩnh)"
issue: 558
month: 12
year: 2023
magazine_pages: "13–16"
lang: vi
permalink: /thtt/558/04-khai-thac-tinh-chat-doi-xung-trong-hinh-hoc-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Năm học 2022–2023 là năm học đầu tiên Bộ Giáo dục và Đào tạo thực hiện chương trình mới đối với học sinh lớp 10. Tuy có một số bỡ ngỡ và khó khăn nhưng học sinh và giáo viên cũng dần quen với chương trình mới và chủ động bắt nhịp kịp. Nội dung hình học phẳng lớp 10 khá hay trong đó có hình học tọa độ phẳng là nội dung chính. Trong bài viết này, chúng tôi mạnh dạn khai thác sâu chủ đề sử dụng tính chất đối xứng trong hình học phẳng để giải toán.

### 1. Tính đối xứng qua đường phân giác

**Thí dụ 1.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có phương trình đường cao $BH: 3x + 4y + 10 = 0$, phương trình đường phân giác trong $AK: x - y + 1 = 0$, điểm $M(0; 2)$ thuộc đường thẳng $AB$ và $MC = \sqrt{2}$. Tìm tọa độ điểm $C$ của tam giác $ABC$.*

- **A.** $C(1; 1)$ hoặc $C\!\left(\dfrac{31}{25}; \dfrac{33}{25}\right)$
- **B.** $C\!\left(\dfrac{31}{25}; \dfrac{33}{25}\right)$
- **C.** $C(1; 1)$
- **D.** $C(1; -1)$.

**Phân tích bài toán.**
- Đầu tiên ta nhận thấy rằng khi có phương trình đường cao $BH$ nếu trên đường thẳng $AC$ có tọa độ một điểm ta sẽ lập được phương trình đường thẳng $AC$.
- Khi đã có phương trình đường thẳng $AC$ ta dễ dàng tìm được tọa độ các đỉnh của tam giác.
- Vậy mấu chốt bài toán là làm sao trên $AC$ xác định tọa độ một điểm, để lập phương trình $AC$?
- Ta để ý rằng nếu gọi $M'$ là điểm đối xứng với $M$ qua đường phân giác trong $AK$, $I$ là giao điểm $MM'$ và $AK$ lúc đó $M'$ thuộc $AC$ và $I$ là trung điểm $MM'$.
- Ta sẽ lập được phương trình $MM'$ đi qua $M$ và vuông góc với $AK$, từ đó tìm được tọa độ điểm $I$, mà $I$ là trung điểm $MM'$ nên ta suy ra tọa độ $M'$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-td1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 — Đối xứng qua đường phân giác">
  <figcaption>Hình vẽ Thí dụ 1</figcaption>
</figure>

Gọi $M'$ là điểm đối xứng của $M$ qua đường phân giác trong $AK$, lúc đó $M'$ thuộc $AC$; $I$ là giao điểm $MM'$ và $AK$.

Ta có đường thẳng $MM'$ đi qua $M$ và vuông góc với $AK$ có phương trình là: $x + y - 2 = 0$. Lúc đó tọa độ điểm $I$ là nghiệm của hệ:
$$\begin{cases} x - y + 1 = 0 \\ x + y - 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{1}{2} \\ y = \dfrac{3}{2} \end{cases} \Rightarrow I\!\left(\frac{1}{2}; \frac{3}{2}\right).$$

Mà $I$ là trung điểm của $MM'$, suy ra $M'(1; 1)$. Đường thẳng $AC$ đi qua $M'$ và vuông góc với $BH$ có phương trình là: $4x - 3y - 1 = 0$.

Lúc đó tọa độ điểm $A$ là nghiệm của hệ:
$$\begin{cases} x - y + 1 = 0 \\ 4x - 3y - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = 5 \end{cases} \Rightarrow A(4; 5).$$

Suy ra đường thẳng $AB$ đi qua $A$ và $M$ có phương trình: $3x - 4y + 8 = 0$.

Lúc đó tọa độ điểm $B$ là nghiệm của hệ:
$$\begin{cases} 3x + 4y + 10 = 0 \\ 3x - 4y + 8 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -3 \\ y = -\dfrac{1}{4} \end{cases} \Rightarrow B\!\left(-3; -\frac{1}{4}\right).$$

Mặt khác điểm $C$ thuộc đường thẳng $AC$ nên gọi $C\!\left(c; \dfrac{4c - 1}{3}\right)$, từ $MC = \sqrt{2}$ suy ra $C(1; 1)$ hoặc $C\!\left(\dfrac{31}{25}; \dfrac{33}{25}\right)$. **Chọn A.**

**Ghi nhớ.**
- Một câu hỏi mà học sinh thường hay thắc mắc vì sao thầy lại lấy điểm đối xứng qua đường phân giác là $M$ mà không phải là $B$ hay $C$. Nếu em chọn điểm đối xứng của $B$ hay $C$ qua đường phân giác liệu có được không?
- Ở đây ta cần xác định một điểm trên cạnh $AC$, nên ta sẽ lấy điểm đối xứng qua đường phân giác $AK$ của $M$ hoặc $B$. Mà tọa độ $B$ chưa biết nên hiển nhiên ta phải tìm điểm đối xứng với $M$ qua $AK$.
- Hoàn toàn tương tự thí dụ 1, thí dụ 2 sau đây một lần nữa khắc sâu cho ta dạng toán này.

**Thí dụ 2.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình chữ nhật $ABCD$ có $D(-1; 3)$, phương trình phân giác trong góc $A$ là $(d): x - y + 6 = 0$. Tìm tọa độ điểm $B$ biết $y_B > 0$, $|x_A| = |y_A|$, và diện tích hình chữ nhật là $18$.*

- **A.** $B(-3; -12)$
- **B.** $B(-3; 6)$ hoặc $B(-3; -12)$
- **C.** $B(-3; 6)$
- **D.** $B(-3; 12)$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-td2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 — Hình chữ nhật ABCD">
  <figcaption>Hình vẽ Thí dụ 2</figcaption>
</figure>

Gọi $D'$ là điểm đối xứng của $D$ qua đường thẳng $(d)$, lúc đó $D'$ thuộc $AB$. Gọi $I$ là giao điểm của $(d)$ và $DD'$. Lúc đó tương tự thí dụ 1 ta sẽ tìm được tọa độ điểm $I(-2; 4)$. Mà $I$ là trung điểm của $DD'$ suy ra $D'(-3; 5)$. Dễ thấy tam giác $ADI$ vuông cân tại $I$ suy ra $AI = DI = \sqrt{2}$. Lúc đó tọa độ điểm $A$ là nghiệm của hệ:
$$\begin{cases} x - y + 6 = 0 \\ (x + 2)^2 + (y - 4)^2 = 2. \end{cases}$$

Suy ra $A(-1; 5)$ (loại do giả thiết $|x_A| = |y_A|$) hoặc $A(-3; 3)$ (thỏa mãn).

Vậy đường thẳng $AB$ đi qua $A$ và $D'$ có phương trình $x + 3 = 0$, suy ra $B(-3; b)$.

Mặt khác $AD = 2 \Rightarrow AB = \dfrac{S}{AD} = \dfrac{18}{2} = 9$, suy ra:
$$\sqrt{(b - 3)^2} = 9 \Leftrightarrow |b - 3| = 9 \Leftrightarrow \left[\begin{array}{l} b = 6 \\ b = -12 \end{array}\right.$$
$\Rightarrow B(-3; -12)$ (loại, vì $y_B < 0$) hoặc $B(-3; 6)$ (thỏa mãn). **Chọn C.**

### 2. Tính đối xứng của hình vuông, hình chữ nhật, hình thoi, hình bình hành

Ta biết rằng hình vuông, hình chữ nhật, hình thoi, hình bình hành luôn nhận giao điểm hai đường chéo làm tâm đối xứng. Ta sẽ sử dụng tính chất này để xét các thí dụ sau:

**Thí dụ 3.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình chữ nhật $ABCD$ có $I(6; 2)$ với $I$ là giao điểm $AC$ và $BD$, điểm $M(1; 5)$ thuộc $AB$ và trung điểm $E$ của $CD$ thuộc đường thẳng $(\Delta): x + y - 5 = 0$ (bản in gốc ghi $4x + 3y - 12 = 0$, trong lời giải dùng $E(m; 5 - m)$). Viết phương trình đường thẳng $AB$.*

- **A.** $y - 5 = 0$
- **B.** $y - 5 = 0$ hoặc $x - 4y + 19 = 0$
- **C.** $x - 4y + 19 = 0$
- **D.** $x - 4y - 19 = 0$.

**Phân tích bài toán.**
- Muốn viết phương trình đường thẳng $AB$ ta cần biết một điểm thuộc nó và một vectơ pháp tuyến hoặc ta tìm một vectơ chỉ phương rồi suy ra vectơ pháp tuyến.
- Ở đây giả thiết đã cho tọa độ điểm $M$. Do đó ta tìm tọa độ vectơ pháp tuyến hoặc vectơ chỉ phương của $AB$.
- Ta để ý rằng hình chữ nhật có điểm $I$ là tâm đối xứng, do đó nếu ta gọi $N$ là điểm đối xứng với $M$ qua tâm $I$, lúc đó $N$ thuộc $CD$ và $I$ là trung điểm $MN$. Ta tìm được tọa độ điểm $N$.
- Nếu tìm được tọa độ điểm $E$ thì do $EN \parallel AB$ nên $\overrightarrow{EN}$ là một vectơ chỉ phương của đường thẳng $AB$, lúc đó sẽ suy ra vectơ pháp tuyến của đường thẳng $AB$ (chú ý: nếu $\vec{u}(a, b)$ là vectơ chỉ phương của đường thẳng $AB$ thì $\vec{n}(b, -a)$ hoặc $\vec{n}(-b, a)$ là một vectơ pháp tuyến của đường thẳng $AB$).
- Ta thấy việc tìm tọa độ điểm $E$ là dễ dàng, thật vậy do $E$ thuộc $(\Delta)$ nên ta gọi $E(m; 5 - m)$, và do $IE \perp EN \Leftrightarrow \overrightarrow{IE} \cdot \overrightarrow{EN} = 0$ từ đó ta sẽ tìm tọa độ điểm $E$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-td3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 — Tâm đối xứng hình chữ nhật">
  <figcaption>Hình vẽ Thí dụ 3</figcaption>
</figure>

Gọi $N$ là điểm đối xứng của $M$ qua $I$ thì $N$ thuộc $CD$. Lúc đó $I$ là trung điểm của $MN$ suy ra $N(11; -1)$. Vì điểm $E$ thuộc đường thẳng $\Delta$ nên gọi $E(m; 5 - m)$, suy ra:
$$\overrightarrow{IE}(m - 6; 3 - m); \quad \overrightarrow{NE}(m - 11; 6 - m).$$

Ta có: $\overrightarrow{IE} \perp \overrightarrow{NE} \Leftrightarrow \overrightarrow{IE} \cdot \overrightarrow{NE} = 0 \Leftrightarrow m = 6$ hoặc $m = 7$.

- Với $m = 6$ suy ra $E(6; -1)$ lúc đó ta có đường thẳng $AB$ đi qua $M$ và có vectơ chỉ phương $\overrightarrow{EN}$ có phương trình $y - 5 = 0$.
- Với $m = 7$ suy ra $E(7; -2)$ lúc đó ta có đường thẳng $AB$ đi qua $M$ và có vectơ chỉ phương $\overrightarrow{EN}$ có phương trình $x - 4y + 19 = 0$. **Chọn B.**

**Chú ý.** Nếu thay hình chữ nhật trong bài toán trên bằng hình vuông thì cách giải bài toán hoàn tương tự. Cụ thể ta xét thí dụ 4 sau:

**Thí dụ 4.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình vuông $ABCD$ có tâm $I\!\left(\dfrac{3}{2}; \dfrac{1}{2}\right)$, các đường thẳng $AB, CD$ lần lượt đi qua các điểm $M(-4; -1); N(-2; -4)$. Tìm tọa độ các đỉnh của hình vuông biết $B$ có hoành độ âm.*

**Phân tích bài toán.**
- Đầu tiên khi đọc bài toán ta có suy nghĩ rằng nếu viết được phương trình đường thẳng $AB$, lúc đó nếu gọi $H$ là hình chiếu vuông góc của $I$ trên $AB$ ta sẽ tìm được tọa độ của $H$. Lại có tam giác $AHI$ vuông cân tại $H$ nên $IH = AH$ từ đó ta tìm được tọa độ điểm $A$.
- Do $H$ là trung điểm $AB$ nên ta tìm được tọa độ điểm $B$.
- Khi đã tìm được tọa độ điểm $A, B$ ta dễ dàng tìm được tọa độ các đỉnh còn lại của hình vuông.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-04-td4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4 — Tâm đối xứng hình vuông">
  <figcaption>Hình vẽ Thí dụ 4</figcaption>
</figure>

Gọi $N'$ là điểm đối xứng của $N$ qua tâm $I$, lúc đó $N'$ thuộc $AB$. Từ $I$ là trung điểm của $NN'$ suy ra $N'(5; 5)$. Lúc đó đường thẳng $AB$ đi qua $M, N'$ có phương trình $2x - 3y + 5 = 0$. Gọi $H$ là trung điểm của $AB$ lúc đó $IH \perp MN'$. Vì $H$ thuộc $AB$ nên $H\!\left(m; \dfrac{2m + 5}{3}\right)$. Ta có:
$$IH \perp MN' \Leftrightarrow \overrightarrow{IH} \cdot \overrightarrow{MN'} = 0 \Leftrightarrow m = \frac{1}{2} \Rightarrow H\!\left(\frac{1}{2}; 2\right).$$

Gọi $A\!\left(a; \dfrac{2a + 5}{3}\right)$, do tam giác $AHI$ vuông cân tại $H$ nên $HA = HI$ suy ra $a = 2 \Rightarrow A(2; 3)$.

Mà $H$ là trung điểm $AB$ suy ra $B(-1; 1)$. Dễ dàng tìm được $C(1; -2); D(4; 0)$. *(Ghi chú: bản in gốc ghi $a = 3 \Rightarrow A(2; 3)$ và $C(1; 2)$).*

**Kết luận.** Qua thí dụ 3 và thí dụ 4 trên ta rút ra một nhận xét rằng nếu đề bài cho tọa độ tâm đối xứng $I$ của hình chữ nhật hay hình vuông và tọa độ $2$ điểm $M, N$ lần lượt thuộc hai cạnh đối thì thường ta sẽ lấy $M'$ đối xứng với $M$ hoặc $N'$ đối xứng với $N$ qua tâm $I$. Lúc đó ta sẽ tìm được tọa độ $M'$ hoặc $N'$ và kết hợp với tính vuông góc hoặc mối liên hệ giữa độ dài các đoạn thẳng để giải quyết bài toán.

### Một số bài tập tự luyện

1. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ với $A(1; -2)$, phương trình đường cao $CH: x + y - 5 = 0$, phương trình đường phân giác trong $BN: 2x + y + 5 = 0$. Tìm tọa độ $B$ và $C$.
2. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ vuông tại $A$, có đỉnh $C(-4; 1)$, phân giác trong góc $A$ có phương trình $x + y - 5 = 0$. Viết phương trình đường thẳng $BC$, biết diện tích tam giác $ABC$ bằng $24$ và đỉnh $A$ có hoành độ dương.
3. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có đỉnh $B(-4; 1)$, trọng tâm $G(1; 1)$ và đường thẳng chứa đường phân giác trong góc $A$ có phương trình $x - y - 1 = 0$. Tìm tọa độ đỉnh $A$ và $C$.
4. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có phương trình đường phân giác trong $CD: 2x + y + 5 = 0$, phương trình đường cao $AH: 2x + y + 11 = 0$. Cạnh $AC$ đi qua $M(0; -14)$. Tìm tọa độ các đỉnh của tam giác $ABC$, biết rằng diện tích tam giác $ABC$ bằng $16$.
5. Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình vuông $ABCD$. Gọi $M$ là trung điểm cạnh $BC$, $N$ là điểm trên cạnh $CD$ sao cho $CN = 2ND$. Giả sử $M\!\left(\dfrac{11}{2}; \dfrac{1}{2}\right)$ và đường thẳng $AN$ có phương trình $2x - y - 3 = 0$. Tìm tọa độ điểm $A$.
6. Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình vuông $ABCD$ có điểm $M$ là trung điểm $AB$ và $N$ thuộc đoạn $AC$ sao cho $AN = 3NC$. Viết phương trình đường thẳng $CD$, biết rằng $M(1; 2)$ và $N(2; -1)$.
