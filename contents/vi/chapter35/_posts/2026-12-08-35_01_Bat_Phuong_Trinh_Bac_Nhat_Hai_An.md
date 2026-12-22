---
layout: post
title: "Bất phương trình bậc nhất hai ẩn"
chapter: '35'
order: 1
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Định nghĩa bất phương trình bậc nhất hai ẩn ax + by <= c và cách biểu diễn miền nghiệm là một nửa mặt phẳng trên Oxy."
---

Ở lớp 9, nghiệm của bất phương trình bậc nhất một ẩn là một khoảng hay nửa khoảng trên trục số. Khi bước sang hai đại lượng cùng biến thiên $(x; y)$, tập nghiệm không còn nằm trên một đường thẳng nữa mà mở rộng thành **cả một nửa mặt phẳng** trên hệ trục tọa độ $Oxy$. Thật bất ngờ là để xác định đúng nửa mặt phẳng ấy, ta chỉ cần vẽ một đường thẳng biên và kiểm tra duy nhất **một điểm thử**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **bất phương trình bậc nhất hai ẩn** dạng $ax + by \le c$ (hoặc $<, \ge, >$) với $a, b$ không đồng thời bằng $0$;
- kiểm tra một cặp số $(x_0; y_0)$ có phải là **nghiệm** của bất phương trình hay không;
- biểu diễn chính xác **miền nghiệm** của bất phương trình bậc nhất hai ẩn trên mặt phẳng tọa độ $Oxy$ và thiết lập bất phương trình từ bài toán thực tế.

</div>

## Bài toán mở đầu

Một cửa hàng bán lẻ có ngân sách tối đa $200\,000$ đồng để nhập hai loại bút bi: bút loại A giá $10\,000$ đồng/chiếc và bút loại B giá $20\,000$ đồng/chiếc. Gọi $x$ và $y$ lần lượt là số bút loại A và loại B nhập về ($x, y \ge 0$). Điều kiện không vượt quá ngân sách được viết thành:

$$10\,000x + 20\,000y \le 200\,000 \iff x + 2y \le 20.$$

Khác với phương trình $x + 2y = 20$ chỉ lấy các điểm nằm **trên** đường thẳng (tiêu hết sạch $200\,000$ đồng), ở đây bất kỳ phương án nhập hàng nào tiêu ít hơn hoặc bằng $200\,000$ đồng đều hợp lệ. Trên mặt phẳng tọa độ $Oxy$, tập hợp vô số cặp $(x; y)$ thỏa mãn điều kiện đó tạo thành một vùng mặt phẳng rộng lớn.

**Câu hỏi:** Đường thẳng $x + 2y = 20$ chia mặt phẳng $Oxy$ thành hai nửa, vậy làm thế nào biết chắc chắn nửa mặt phẳng nào là miền nghiệm của $x + 2y \le 20$, và vì sao chỉ cần thử đúng một điểm là đủ cho cả nửa mặt phẳng?

## Trực giác và Khám phá

Hãy tưởng tượng đường thẳng $d: ax + by = c$ giống như một **bức tường** chia mặt phẳng $Oxy$ thành hai vùng hoàn toàn tách biệt:

- Trên bức tường $d$, giá trị của biểu thức $F(x; y) = ax + by$ luôn đúng bằng $c$.
- Khi bạn di chuyển liên tục trong cùng một nửa mặt phẳng mà **không bao giờ bước qua bức tường $d$**, giá trị của $ax + by$ không thể nhảy từ nhỏ hơn $c$ sang lớn hơn $c$ được (vì muốn đổi từ $< c$ sang $> c$ thì bắt buộc phải đi qua lúc bằng $c$, tức chạm vào đường thẳng $d$!).

Hệ quả cực kỳ gọn gàng: **mọi điểm nằm cùng một phía so với đường thẳng $d$ đều cho cùng một dấu so sánh** (tất cả đều làm $ax + by < c$, hoặc tất cả đều làm $ax + by > c$). Nhờ vậy, ta chỉ cần chọn một điểm thử $M(x_0; y_0)$ nằm ngoài $d$ (tốt nhất là gốc tọa độ $O(0; 0)$ nếu $d$ không đi qua $O$): nếu $M$ thỏa mãn thì **cả nửa mặt phẳng chứa $M$** đều là nghiệm; ngược lại thì nửa bên kia là nghiệm!

Hãy bấm vào bất kỳ điểm nào trên mặt phẳng $Oxy$ trong minh họa tương tác dưới đây để kiểm tra điểm đó có nằm trong miền nghiệm (vùng tô xanh) hay không:

{% include interactive-frame.html path="interactives/chapter35/half-plane.html" title="Minh hoạ: Miền nghiệm bất phương trình hai ẩn" description="Bấm chọn điểm M(x₀; y₀) để kiểm tra miền nghiệm của bất phương trình bậc nhất hai ẩn." height="330px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bất phương trình bậc nhất hai ẩn).** **Bất phương trình bậc nhất hai ẩn** $x, y$ có dạng tổng quát là:

$$ax + by \le c \quad (\text{hoặc } ax + by < c,\; ax + by \ge c,\; ax + by > c),$$

trong đó $a, b, c$ là những số thực đã cho, với **$a$ và $b$ không đồng thời bằng $0$** (tức $a^2 + b^2 \neq 0$).
- Cặp số $(x_0; y_0)$ gọi là một **nghiệm** của bất phương trình nếu khi thay $x = x_0, y = y_0$ vào bất phương trình, ta được một bất đẳng thức đúng.
- Trong mặt phẳng tọa độ $Oxy$, tập hợp các điểm có tọa độ là nghiệm của bất phương trình được gọi là **miền nghiệm** của bất phương trình đó.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Ba bước biểu diễn miền nghiệm của $ax + by \le c$).**
1. **Vẽ đường biên:** Vẽ đường thẳng $d: ax + by = c$ trên mặt phẳng tọa độ $Oxy$ (vẽ **nét liền** nếu bất phương trình có dấu $\le$ hoặc $\ge$; vẽ **nét đứt** nếu là dấu $<$ hoặc $>$).
2. **Chọn điểm thử:** Lấy một điểm $M(x_0; y_0)$ **không nằm trên $d$** (thường chọn gốc tọa độ $O(0; 0)$ nếu $c \neq 0$).
3. **Thử và kết luận:** Tính $ax_0 + by_0$ rồi so sánh với $c$:
   - Nếu thỏa mãn bất đẳng thức $\implies$ nửa mặt phẳng bờ $d$ **chứa $M$** là miền nghiệm (gạch bỏ nửa mặt phẳng còn lại).
   - Nếu không thỏa mãn $\implies$ nửa mặt phẳng bờ $d$ **không chứa $M$** là miền nghiệm (gạch bỏ nửa mặt phẳng chứa $M$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Chọn nhầm $O(0; 0)$ làm điểm thử khi $c = 0$:** Nếu bất phương trình là $2x - y \ge 0$, đường thẳng $2x - y = 0$ đi qua ngay gốc $O(0; 0)$! Khi đó $O$ nằm trên bờ $d$ nên không thể phân biệt hai nửa mặt phẳng — hãy chọn điểm khác ngoài $d$ như $M(1; 0)$.
2. **Quên phân biệt nét liền và nét đứt:** Với $<$ hoặc $>$, các điểm nằm trên đường thẳng $d$ **không** phải là nghiệm nên bắt buộc phải vẽ $d$ bằng **nét đứt** (và ghi chú rõ không kể bờ $d$).
3. **Gạch nhầm phần miền nghiệm:** Cần quy ước nhất quán (thường là gạch bỏ phần **không** phải miền nghiệm) và ghi chú rõ ràng trên hình vẽ.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm tra nghiệm và biểu diễn miền nghiệm khi $c \neq 0$).** Biểu diễn miền nghiệm của bất phương trình $2x - y > 4$. Điểm $A(3; 1)$ có thuộc miền nghiệm không?

**Lời giải.**
- **Bước 1:** Vẽ đường thẳng $d: 2x - y = 4$ đi qua hai điểm $(0; -4)$ và $(2; 0)$. Vì dấu là $>$ (ngặt), ta vẽ $d$ bằng **nét đứt**.
- **Bước 2:** Chọn điểm thử là gốc tọa độ $O(0; 0)$ (không nằm trên $d$).
- **Bước 3:** Thay $(0; 0)$ vào vế trái: $2(0) - 0 = 0 > 4$ (khẳng định **sai**!).
- **Kết luận:** Miền nghiệm là nửa mặt phẳng bờ $d$ **không chứa gốc $O$** (không kể đường thẳng $d$).
- Kiểm tra $A(3; 1)$: $2(3) - 1 = 5 > 4$ (đúng), vậy $A(3; 1)$ thuộc miền nghiệm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Trường hợp đường biên đi qua gốc tọa độ $c = 0$).** Biểu diễn miền nghiệm của bất phương trình $x + 2y \le 0$.

**Lời giải.**
- **Bước 1:** Vẽ đường thẳng $d: x + 2y = 0$ đi qua $O(0; 0)$ và $B(2; -1)$ bằng **nét liền** (vì có dấu $\le$).
- **Bước 2:** Vì $d$ đi qua $O(0; 0)$, ta không thể chọn $O$ làm điểm thử. Ta chọn điểm $M(1; 0)$ (nằm ngoài $d$).
- **Bước 3:** Thay $M(1; 0)$ vào vế trái: $1 + 2(0) = 1 \le 0$ (khẳng định **sai**).
- **Kết luận:** Miền nghiệm là nửa mặt phẳng bờ $d$ **không chứa điểm $M(1; 0)$**, kể cả đường thẳng $d$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Trường hợp khuyết một ẩn).** Biểu diễn miền nghiệm của các bất phương trình sau trên mặt phẳng $Oxy$:
1. $x \ge -2$;
2. $y < 3$.

**Lời giải.**
1. Đường biên $x = -2$ là đường thẳng song song với trục tung $Oy$, cắt trục hoành tại $(-2; 0)$ (vẽ **nét liền**). Thử $O(0; 0)$: $0 \ge -2$ (đúng). Vậy miền nghiệm là nửa mặt phẳng bên phải đường thẳng $x = -2$ (kể cả bờ).
2. Đường biên $y = 3$ là đường thẳng song song với trục hoành $Ox$, cắt trục tung tại $(0; 3)$ (vẽ **nét đứt**). Thử $O(0; 0)$: $0 < 3$ (đúng). Vậy miền nghiệm là nửa mặt phẳng phía dưới đường thẳng $y = 3$ (không kể bờ).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Mô hình hóa bài toán thực tế).** Một bác nông dân định trồng hai loại cây trên một khu đất rộng tối đa $8\text{ ha}$: cây lúa (cần $2$ ngày công/$\text{ha}$) và cây ngô (cần $3$ ngày công/$\text{ha}$). Biết tổng số ngày công bác có thể huy động không vượt quá $18$ ngày công. Viết các bất phương trình bậc nhất hai ẩn mô tả điều kiện diện tích trồng lúa $x\text{ (ha)}$ và trồng ngô $y\text{ (ha)}$, rồi kiểm tra phương án $(x; y) = (4; 3)$ có khả thi không.

**Lời giải.**
- Điều kiện diện tích không âm: $x \ge 0$, $y \ge 0$.
- Điều kiện tổng diện tích không quá $8\text{ ha}$: $x + y \le 8$.
- Điều kiện ngày công không quá $18$: $2x + 3y \le 18$.

Kiểm tra phương án $(4; 3)$:
- $4 \ge 0, 3 \ge 0$ (đúng);
- $4 + 3 = 7 \le 8$ (đúng);
- $2(4) + 3(3) = 8 + 9 = 17 \le 18$ (đúng).

Vậy phương án trồng $4\text{ ha}$ lúa và $3\text{ ha}$ ngô hoàn toàn khả thi.
</div>

## Ứng dụng

- **Phân bổ ngân sách và Dinh dưỡng:** Khi phối hợp hai loại thực phẩm giàu đạm và chất xơ để đảm bảo lượng calo tối thiểu $2\,000\text{ kcal}$/ngày, điều kiện $c_1 x + c_2 y \ge 2\,000$ xác định nửa mặt phẳng các thực đơn đạt chuẩn.
- **Đồ họa máy tính và Kiểm tra va chạm (Collision / Clipping):** Trong game $2$D hoặc phần mềm thiết kế, một đường thẳng biên (như bức tường, mép màn hình) có phương trình $ax + by = c$. Để biết nhân vật ở tọa độ $(x_0; y_0)$ đang đứng bên trong hay bên ngoài vùng an toàn, máy tính chỉ việc tính dấu của biểu thức $ax_0 + by_0 - c$ — đúng một phép tính cực nhanh!
- **Học máy (Phân loại tuyến tính):** Các thuật toán phân loại dữ liệu (như SVM hay Logistic Regression) tìm ra một đường thẳng $ax + by = c$ phân chia mặt phẳng dữ liệu thành hai nửa: nửa $ax + by > c$ gán nhãn "Đạt" và nửa $ax + by < c$ gán nhãn "Không đạt".

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Cặp số nào sau đây là nghiệm của bất phương trình $x - 3y < 5$: $M(2; -1)$, $N(4; 0)$, $P(1; -2)$?

<details markdown="1">
<summary>Đáp án</summary>

- Thay $M(2; -1)$: $2 - 3(-1) = 5 < 5$ (sai, loại).
- Thay $N(4; 0)$: $4 - 3(0) = 4 < 5$ (đúng, $N$ là nghiệm).
- Thay $P(1; -2)$: $1 - 3(-2) = 7 < 5$ (sai, loại).

</details>

**Bài 2.** Tìm điều kiện của tham số $m$ để điểm $A(1; m)$ thuộc miền nghiệm của bất phương trình $3x + 2y \ge 9$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $x = 1, y = m$ vào bất phương trình: $3(1) + 2m \ge 9 \iff 2m \ge 6 \iff m \ge 3$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các bất phương trình sau, bất phương trình nào là **bất phương trình bậc nhất hai ẩn**? Giải thích nếu không phải.
a) $2x - 5y \le 10$; $\quad$ b) $x^2 + y > 1$; $\quad$ c) $0x + 0y < 4$; $\quad$ d) $3y \ge 6$.

<details markdown="1">
<summary>Đáp án</summary>

- **a)** $2x - 5y \le 10$ là bất phương trình bậc nhất hai ẩn ($a = 2, b = -5$).
- **b)** Không phải vì ẩn $x$ có bậc $2$.
- **c)** Không phải vì cả $a = 0$ và $b = 0$ đồng thời bằng $0$.
- **d)** $3y \ge 6$ (tức $0x + 3y \ge 6$) **là** bất phương trình bậc nhất hai ẩn vì $a = 0, b = 3$ không đồng thời bằng $0$.

</details>

**Bài 4.** Hãy xác định bất phương trình có miền nghiệm là nửa mặt phẳng được mô tả dưới đây: đường biên đi qua hai điểm $A(4; 0)$ và $B(0; 2)$ (vẽ nét liền), và miền nghiệm chứa gốc tọa độ $O(0; 0)$.

<details markdown="1">
<summary>Đáp án</summary>

Đường thẳng đi qua $(4; 0)$ và $(0; 2)$ có phương trình đoạn chắn $\dfrac{x}{4} + \dfrac{y}{2} = 1 \iff x + 2y = 4$.
Tại $O(0; 0)$: $0 + 2(0) = 0 < 4$. Vì miền nghiệm chứa $O$ và lấy nét liền (kể cả bờ), bất phương trình cần tìm là:

$$x + 2y \le 4.$$

</details>

![Minh họa Bậc 1 & Bậc 2: Kiểm tra điểm nghiệm và xác định bất phương trình từ miền nghiệm]({{ site.baseurl }}/public/images/chapter35/ex_35_01_b1_b2_halfplane.svg)

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một công ty viễn thông cần lắp đặt đường dây cáp nối hai trạm, chi phí nhân công là $3$ triệu đồng/ngày cho nhóm thợ chính ($x$ ngày) và $2$ triệu đồng/ngày cho nhóm thợ phụ ($y$ ngày). Biết tổng chi phí nhân công phải nhỏ hơn $30$ triệu đồng. Viết bất phương trình biểu diễn mối liên hệ giữa $x$ và $y$, và cho biết nếu nhóm thợ chính làm $6$ ngày thì nhóm thợ phụ có thể làm tối đa bao nhiêu ngày (biết $y$ là số nguyên dương)?

<details markdown="1">
<summary>Đáp án</summary>

Bất phương trình: $3x + 2y < 30$ (với $x, y > 0$).
Khi $x = 6$: $3(6) + 2y < 30 \iff 2y < 12 \iff y < 6$.
Vì $y$ là số nguyên dương nên nhóm thợ phụ làm tối đa **$5$ ngày**.

</details>

**Bài 6.** Chứng minh rằng hai bất phương trình $ax + by \le c$ và $-ax - by \ge -c$ có cùng miền nghiệm trên mặt phẳng tọa độ $Oxy$.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi cặp số $(x_0; y_0)$, ta có:

$$ax_0 + by_0 \le c \iff -(ax_0 + by_0) \ge -c \iff -ax_0 - by_0 \ge -c$$

(nhân cả hai vế với $-1 < 0$, đổi chiều bất đẳng thức). Do đó tập hợp các điểm $(x_0; y_0)$ thỏa mãn hai bất phương trình là hoàn toàn trùng nhau.

</details>

![Minh họa Bậc 3: Miền nghiệm bài toán chi phí lắp đặt cáp viễn thông 3x + 2y < 30]({{ site.baseurl }}/public/images/chapter35/ex_35_01_b3_cable_budget.svg)

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bảng sau liệt kê bốn dạng bất phương trình bậc nhất hai ẩn có chung đường biên $d: x + y = 2$. Hãy điền thông tin về nét vẽ đường biên và việc có chứa gốc $O(0; 0)$ hay không:

| Bất phương trình | Nét vẽ đường biên $d$ | Miền nghiệm có chứa $O(0; 0)$ không? |
| :--- | :--- | :--- |
| $x + y \le 2$ | $\dots$ | $\dots$ |
| $x + y < 2$ | $\dots$ | $\dots$ |
| $x + y \ge 2$ | $\dots$ | $\dots$ |
| $x + y > 2$ | $\dots$ | $\dots$ |

<details markdown="1">
<summary>Đáp án</summary>

- $x + y \le 2$: nét liền, **có** chứa $O(0; 0)$ (vì $0 \le 2$).
- $x + y < 2$: nét đứt, **có** chứa $O(0; 0)$ (vì $0 < 2$).
- $x + y \ge 2$: nét liền, **không** chứa $O(0; 0)$ (vì $0 \ge 2$ sai).
- $x + y > 2$: nét đứt, **không** chứa $O(0; 0)$ (vì $0 > 2$ sai).

</details>

![Minh họa Bậc 4: Bốn dạng miền nghiệm chung đường biên x + y = 2]({{ site.baseurl }}/public/images/chapter35/ex_35_01_b4_four_regions.svg)

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong bài học này, điểm thử $M(x_0; y_0)$ giúp ta chọn một trong hai nửa mặt phẳng. Bây giờ hãy thử nghĩ ngược lại: nếu đường thẳng $d: ax + by = c$ có $b > 0$, ta có thể viết lại $ax + by > c$ thành $y > -\dfrac{a}{b}x + \dfrac{c}{b}$. Khi nhìn dưới dạng $y > mx + k$, liệu em có thể biết ngay nửa mặt phẳng nghiệm nằm **phía trên** hay **phía dưới** đường thẳng $d$ mà không cần thử điểm nào không? Điều gì xảy ra nếu $b < 0$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cặp số nào sau đây là nghiệm của bất phương trình $3x + 2y \ge 6$: $A(1; 1)$, $B(2; 1)$?

<details markdown="1">
<summary>Đáp án</summary>

Thay $A(1; 1)$: $3(1) + 2(1) = 5 < 6$ (loại).
Thay $B(2; 1)$: $3(2) + 2(1) = 8 \ge 6$ (đúng) $\implies B(2; 1)$ là nghiệm.

</details>

**Bài tập 2 (Thông hiểu).** Viết bất phương trình mô tả bài toán: Một xưởng làm $x$ chiếc bàn và $y$ chiếc ghế, mỗi bàn cần $3\text{ giờ}$ và mỗi ghế cần $2\text{ giờ}$ công thợ, tổng thời gian thợ không quá $120\text{ giờ}$.

<details markdown="1">
<summary>Đáp án</summary>

$3x + 2y \le 120$ (với $x, y \in \mathbb{N}$).

</details>

**Bài tập 3 (Vận dụng).** Cho bất phương trình $x + 3y - 6 < 0$. Miền nghiệm của bất phương trình này có chứa gốc toạ độ $O(0; 0)$ không và có lấy đường thẳng biên $x + 3y - 6 = 0$ không?

<details markdown="1">
<summary>Đáp án</summary>

Thay $(0; 0)$: $0 + 0 - 6 = -6 < 0$ (đúng) $\implies$ **có chứa gốc toạ độ $O$**.
Vì dấu là $<$ (ngặt) nên **không lấy** đường thẳng biên.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bất phương trình bậc nhất hai ẩn:** $ax + by \le c$ (hoặc $<, \ge, >$) với $a, b$ không đồng thời bằng $0$.
- **Biểu diễn miền nghiệm:** Vẽ đường biên $ax + by = c$ (nét liền cho $\le, \ge$; nét đứt cho $<, >$) $\to$ chọn một điểm thử ngoài đường biên (thường là $O(0; 0)$ nếu $c \neq 0$) $\to$ giữ lại nửa mặt phẳng thỏa mãn bất phương trình.
</div>
