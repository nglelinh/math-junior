---
layout: post
title: "Phương trình quy về phương trình bậc hai"
chapter: '38'
order: 4
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Cách giải hai dạng phương trình chứa căn thức bậc hai: căn f(x) = căn g(x) và căn f(x) = g(x) bằng phép bình phương và thử lại."
---

Khi giải các phương trình chứa căn bậc hai (còn gọi là phương trình vô tỉ) như $\sqrt{x^2 - 3x + 2} = \sqrt{2x - 4}$ hay $\sqrt{2x^2 - 3} = x$, phép bình phương hai vế giúp ta khử dấu căn để đưa về phương trình bậc hai quen thuộc. Tuy nhiên, bình phương hai vế chỉ là phép biến đổi **hệ quả**, có thể sinh ra **nghiệm ngoại lai** — vì vậy bước kiểm tra điều kiện hoặc thử lại nghiệm đóng vai trò quyết định!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thành thạo hai dạng phương trình quy về bậc hai cơ bản: $\sqrt{ax^2 + bx + c} = \sqrt{dx^2 + ex + f}$ và $\sqrt{ax^2 + bx + c} = dx + e$;
- hiểu rõ bản chất của phép biến đổi hệ quả khi bình phương hai vế và lí do **bắt buộc thử lại nghiệm** (hoặc đặt điều kiện không âm);
- vận dụng phương trình chứa căn để giải các bài toán hình học và khoảng cách thực tế.

</div>

## Bài toán mở đầu

Một tam giác vuông có một cạnh góc vuông dài $x\text{ cm}$, cạnh góc vuông còn lại dài $\sqrt{x + 3}\text{ cm}$ và cạnh huyền dài $(x + 1)\text{ cm}$ ($x > 0$). Theo định lí Pythagore, ta có phương trình:

$$x^2 + \left(\sqrt{x + 3}\right)^2 = (x + 1)^2 \iff \sqrt{x + 3} = \sqrt{2x + 1}.$$

Hoặc ở một bài toán khác, bạn Minh giải phương trình $\sqrt{x^2 - 6x + 5} = \sqrt{2x - 7}$ bằng cách bình phương hai vế được $x^2 - 8x + 12 = 0$, tìm ra $x = 2$ và $x = 6$. Nhưng khi thay $x = 2$ vào phương trình ban đầu, bạn giật mình thấy biểu thức dưới dấu căn bị âm ($\sqrt{-3}$)!

**Câu hỏi:** Tại sao phép bình phương hai vế vốn hợp lệ lại tạo ra một "nghiệm giả" $x = 2$ như vậy, và làm thế nào để loại bỏ triệt để nghiệm ngoại lai?

## Trực giác và Khám phá

Hãy xem xét điều gì xảy ra khi ta bình phương hai vế của một phương trình $A = B$:
- Nếu $A = B$ thì chắc chắn $A^2 = B^2$.
- Nhưng chiều ngược lại **không đúng**: $A^2 = B^2$ cho phép cả $A = B$ **lẫn** $A = -B$!

Khi giải $\sqrt{f(x)} = g(x)$ rồi bình phương thành $f(x) = [g(x)]^2$:
- Phương trình mới có thể cho ra nghiệm làm $g(x) < 0$. Khi đó $\sqrt{f(x)} = \lvert g(x) \rvert = -g(x) \neq g(x)$ — tức nghiệm đó thực ra là nghiệm của $\sqrt{f(x)} = -g(x)$, chứ **không** phải của phương trình ban đầu!
- Tương tự, khi giải $\sqrt{f(x)} = \sqrt{g(x)}$ rồi bình phương thành $f(x) = g(x)$, phương trình mới chỉ đảm bảo $f(x)$ và $g(x)$ **bằng nhau**, chứ chưa đảm bảo chúng **không âm**! Nếu cả hai cùng bằng $-3$ thì $f(x) = g(x)$ vẫn đúng, nhưng $\sqrt{-3}$ lại vô nghĩa trên tập số thực.

<div class="content-box insight-box textbook-block" markdown="1">
**Hai con đường an toàn tuyệt đối (SGK GDPT 2018):**
1. **Cách 1 (Bình phương hệ quả + Thử lại):** Bình phương hai vế để giải phương trình bậc hai, sau đó **thay trực tiếp từng nghiệm** vào phương trình ban đầu (hoặc kiểm tra điều kiện có nghĩa và không âm) để giữ lại nghiệm đúng.
2. **Cách 2 (Biến đổi tương đương):**
   - $\sqrt{f(x)} = \sqrt{g(x)} \iff \begin{cases} f(x) \ge 0 \text{ (hoặc } g(x) \ge 0) \\ f(x) = g(x). \end{cases}$
   - $\sqrt{f(x)} = g(x) \iff \begin{cases} g(x) \ge 0 \\ f(x) = [g(x)]^2. \end{cases}$ *(Lưu ý: không cần đặt thêm $f(x) \ge 0$ vì $f(x) = [g(x)]^2 \ge 0$ đã tự động đảm bảo rồi!)*
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Giải phương trình dạng $\sqrt{f(x)} = \sqrt{g(x)}$).**
- **Bước 1:** Bình phương hai vế đưa về phương trình $f(x) = g(x)$ (phương trình bậc nhất hoặc bậc hai).
- **Bước 2:** Giải phương trình $f(x) = g(x)$ để tìm các giá trị của $x$.
- **Bước 3:** Thay các giá trị tìm được vào một trong hai biểu thức $f(x)$ hoặc $g(x)$ để kiểm tra điều kiện $f(x) \ge 0$ (hoặc thử lại trực tiếp vào phương trình gốc), loại bỏ nghiệm ngoại lai và kết luận.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Giải phương trình dạng $\sqrt{f(x)} = g(x)$).**
- **Bước 1:** Bình phương hai vế đưa về phương trình $f(x) = [g(x)]^2$.
- **Bước 2:** Giải phương trình $f(x) = [g(x)]^2$.
- **Bước 3:** **Thử lại** từng nghiệm vừa tìm được vào phương trình ban đầu $\sqrt{f(x)} = g(x)$ (đặc biệt kiểm tra $g(x) \ge 0$ và hai vế bằng nhau), loại nghiệm ngoại lai và kết luận.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Quên thử lại nghiệm sau khi bình phương:** Đây là lỗi mất điểm phổ biến nhất! Luôn nhớ bước cuối cùng là thử lại hoặc đối chiếu điều kiện $g(x) \ge 0$.
2. **Dùng sai dấu tương đương ($\iff$) khi bình phương hai vế:** Khi chưa có điều kiện $g(x) \ge 0$ (hoặc $f(x) \ge 0$), không được viết $\sqrt{f(x)} = g(x) \iff f(x) = [g(x)]^2$, mà phải dùng dấu suy ra ($\implies$) hoặc viết lời văn *"Bình phương hai vế, ta được phương trình hệ quả:"*.
3. **Khai triển sai $[g(x)]^2$:** Với $\sqrt{2x^2 - 4x + 9} = x + 1$, vế phải bình phương là $(x + 1)^2 = x^2 + 2x + 1$, nhiều bạn viết nhầm thành $x^2 + 1$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phương trình có nghiệm ngoại lai do điều kiện dưới căn âm).** Giải phương trình: $\sqrt{x^2 - 6x + 5} = \sqrt{2x - 7}$.

**Lời giải.** Bình phương hai vế của phương trình, ta được phương trình hệ quả:

$$x^2 - 6x + 5 = 2x - 7 \iff x^2 - 8x + 12 = 0.$$

Giải phương trình bậc hai trên được $x = 2$ hoặc $x = 6$.
Thử lại vào điều kiện $2x - 7 \ge 0$:
- Với $x = 2$: $2 \cdot 2 - 7 = -3 < 0 \implies$ **loại** (cả hai biểu thức dưới căn đều âm).
- Với $x = 6$: $2 \cdot 6 - 7 = 5 \ge 0$ (và $6^2 - 6 \cdot 6 + 5 = 5 \ge 0$) $\implies$ **nhận**.

Vậy tập nghiệm của phương trình là $S = \{6\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dạng $\sqrt{f(x)} = g(x)$ vô nghiệm).** Giải phương trình: $\sqrt{x^2 + 2x - 3} = x + 1$.

**Lời giải.** Điều kiện cần để phương trình có nghiệm là vế phải không âm: $x + 1 \ge 0 \iff x \ge -1$.
Bình phương hai vế:

$$x^2 + 2x - 3 = (x + 1)^2 \iff x^2 + 2x - 3 = x^2 + 2x + 1 \iff -3 = 1 \text{ (vô lí!)}.$$

Vậy phương trình đã cho **vô nghiệm** ($S = \varnothing$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dạng $\sqrt{f(x)} = g(x)$ có cả hai nghiệm đều thoả mãn).** Giải phương trình: $\sqrt{2x^2 - 4x + 9} = x + 1$.

**Lời giải.** Bình phương hai vế của phương trình:

$$2x^2 - 4x + 9 = (x + 1)^2 \iff 2x^2 - 4x + 9 = x^2 + 2x + 1 \iff x^2 - 6x + 8 = 0.$$

Giải ra hai nghiệm $x = 2$ và $x = 4$.
Thử lại trực tiếp vào phương trình ban đầu:
- Với $x = 2$: $\text{VT} = \sqrt{2 \cdot 2^2 - 4 \cdot 2 + 9} = \sqrt{9} = 3$; $\text{VP} = 2 + 1 = 3 \implies$ **nhận** $x = 2$.
- Với $x = 4$: $\text{VT} = \sqrt{2 \cdot 4^2 - 4 \cdot 4 + 9} = \sqrt{25} = 5$; $\text{VP} = 4 + 1 = 5 \implies$ **nhận** $x = 4$.

Vậy tập nghiệm của phương trình là $S = \{2; 4\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải quyết Bài toán mở đầu — Định lí Pythagore).** Tìm $x > 0$ trong tam giác vuông có hai cạnh góc vuông là $x$, $\sqrt{x + 3}$ và cạnh huyền là $x + 1$.

**Lời giải.** Theo định lí Pythagore:

$$x^2 + \left(\sqrt{x + 3}\right)^2 = (x + 1)^2 \iff x^2 + x + 3 = x^2 + 2x + 1 \iff x = 2.$$

Kiểm tra: với $x = 2 > 0$, ba cạnh tam giác là $2\text{ cm}$, $\sqrt{5}\text{ cm}$ và $3\text{ cm}$; ta có $2^2 + (\sqrt{5})^2 = 4 + 5 = 9 = 3^2$ (đúng). Vậy $x = 2$.
</div>

## Ứng dụng

Phương trình chứa căn bậc hai xuất hiện tự nhiên mỗi khi bài toán gắn với **khoảng cách** (công thức $\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$) hoặc **định lí Pythagore**:

- **Hàng hải và Định vị:** Một tàu thuỷ muốn xác định vị trí $M(x; y)$ cách hai ngọn hải đăng những khoảng cho trước sẽ dẫn tới hệ phương trình chứa căn bậc hai, quy về phương trình bậc hai.
- **Kĩ thuật xây dựng:** Tính chiều dài thanh giằng chéo, độ cao dây cáp cầu treo hoặc kích thước màn hình (tỉ lệ khung hình $16:9$ và đường chéo $d = \sqrt{w^2 + h^2}$).
- **Vật lí (Con lắc và Rơi tự do):** Chu kì con lắc đơn $T = 2\pi\sqrt{\dfrac{l}{g}}$ hay thời gian rơi tự do $t = \sqrt{\dfrac{2h}{g}}$ đều chứa dấu căn, khi tìm ẩn số bên trong căn ta dùng phép bình phương hai vế kèm kiểm tra điều kiện vật lí ($l > 0, h \ge 0$).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Giải phương trình: $\sqrt{2x^2 - 3x + 5} = \sqrt{x^2 + x + 2}$.

<details markdown="1">
<summary>Đáp án</summary>

Bình phương hai vế: $2x^2 - 3x + 5 = x^2 + x + 2 \iff x^2 - 4x + 3 = 0 \implies x = 1$ hoặc $x = 3$.
Thử lại:
- $x = 1$: $1^2 + 1 + 2 = 4 \ge 0$ (nhận).
- $x = 3$: $3^2 + 3 + 2 = 14 \ge 0$ (nhận).
Vậy $S = \{1; 3\}$.

</details>

**Bài 2.** Giải phương trình: $\sqrt{x^2 - 3x + 4} = 2x - 4$.

<details markdown="1">
<summary>Đáp án</summary>

Điều kiện vế phải: $2x - 4 \ge 0 \iff x \ge 2$.
Bình phương hai vế: $x^2 - 3x + 4 = (2x - 4)^2 = 4x^2 - 16x + 16 \iff 3x^2 - 13x + 12 = 0$.
Giải ra $x = 3$ (thoả $x \ge 2$, nhận) hoặc $x = \dfrac{4}{3}$ (loại vì $< 2$).
Vậy nghiệm duy nhất $x = 3$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Giải phương trình: $\sqrt{4x^2 - 4x + 1} = x + 2$.

<details markdown="1">
<summary>Đáp án</summary>

Nhận thấy $4x^2 - 4x + 1 = (2x - 1)^2$, nên phương trình trở thành $\lvert 2x - 1 \rvert = x + 2$ (hoặc giải bằng cách bình phương kèm điều kiện $x + 2 \ge 0 \iff x \ge -2$).
Bình phương hai vế: $4x^2 - 4x + 1 = x^2 + 4x + 4 \iff 3x^2 - 8x - 3 = 0 \implies x = 3$ hoặc $x = -\dfrac{1}{3}$.
Cả hai giá trị đều thoả mãn $x \ge -2$. Thử lại:
- $x = 3$: $\sqrt{25} = 5 = 3 + 2$ (đúng).
- $x = -\dfrac{1}{3}$: $\sqrt{\dfrac{25}{9}} = \dfrac{5}{3} = -\dfrac{1}{3} + 2$ (đúng).
Vậy $S = \left\{-\dfrac{1}{3}; 3\right\}$.

</details>

**Bài 4.** Tìm các giá trị của $x$ để khoảng cách từ điểm $M(x; 2x - 1)$ trên mặt phẳng toạ độ $Oxy$ đến gốc toạ độ $O(0; 0)$ bằng $\sqrt{13}$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $OM = \sqrt{x^2 + (2x - 1)^2} = \sqrt{13}$.
Bình phương hai vế: $x^2 + 4x^2 - 4x + 1 = 13 \iff 5x^2 - 4x - 12 = 0$.
Giải phương trình bậc hai: $\Delta' = 4 + 60 = 64 \implies x = \dfrac{2 + 8}{5} = 2$ hoặc $x = \dfrac{2 - 8}{5} = -\dfrac{6}{5}$.
Vậy $x = 2$ (điểm $M(2; 3)$) hoặc $x = -\dfrac{6}{5}$ (điểm $M\left(-\dfrac{6}{5}; -\dfrac{17}{5}\right)$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm tất cả các giá trị của tham số $m$ để phương trình $\sqrt{x^2 + 2x + 3} = x + m$ có nghiệm.

<details markdown="1">
<summary>Đáp án</summary>

Phương trình tương đương với $\begin{cases} x + m \ge 0 \\ x^2 + 2x + 3 = (x + m)^2 \end{cases} \iff \begin{cases} x \ge -m \\ 2(1 - m)x = m^2 - 3. \end{cases}$
- Nếu $m = 1$: $0x = -2$ (vô nghiệm).
- Nếu $m \neq 1$: $x = \dfrac{m^2 - 3}{2(1 - m)}$. Để có nghiệm cần $x \ge -m$:

$$\dfrac{m^2 - 3}{2(1 - m)} + m \ge 0 \iff \dfrac{m^2 - 3 + 2m - 2m^2}{2(1 - m)} \ge 0 \iff \dfrac{-m^2 + 2m - 3}{2(1 - m)} \ge 0.$$

Nhận thấy tử số $-m^2 + 2m - 3 = -(m - 1)^2 - 2 < 0$ với mọi $m \in \mathbb{R}$, nên phân thức $\ge 0$ khi và chỉ khi mẫu số âm: $2(1 - m) < 0 \iff m > 1$.
Vậy phương trình có nghiệm khi và chỉ khi $m > 1$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

![Minh họa giải mã nghiệm ngoại lai x = 2]({{ site.baseurl }}/public/images/chapter38/ex_38_04_extraneous_root.svg)

**Bài 6.** Khi giải phương trình $\sqrt{x - 1} = x - 3$, bạn Minh đặt điều kiện xác định của căn là $x - 1 \ge 0 \iff x \ge 1$, rồi bình phương hai vế giải ra $x = 2$ và $x = 5$. Thấy cả $2$ và $5$ đều lớn hơn $1$, Minh kết luận $S = \{2; 5\}$.
Bạn Minh đã sai ở đâu? Tại sao điều kiện $x \ge 1$ là **chưa đủ**?

<details markdown="1">
<summary>Đáp án</summary>

Bạn Minh sai vì **chỉ đặt điều kiện cho biểu thức dưới căn ($x - 1 \ge 0$) mà quên đặt điều kiện cho vế phải ($x - 3 \ge 0$)** (hoặc quên thử lại vào phương trình gốc).
Khi $x = 2$, vế trái là $\sqrt{2 - 1} = 1$, còn vế phải là $2 - 3 = -1 \neq 1$! Vậy $x = 2$ là **nghiệm ngoại lai** phải loại, tập nghiệm đúng chỉ là $S = \{5\}$.

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa mô hình chạy dọc bờ và chèo thuyền ra đảo]({{ site.baseurl }}/public/images/chapter38/ex_38_04_boat_island.svg)

**Bài 7 (Câu hỏi mở).** Một người chèo thuyền từ điểm $A$ trên bờ biển thẳng đến điểm $B$ ngoài khơi cách bờ $3\text{ km}$, rồi chạy bộ dọc bờ đến điểm $C$... *(hoặc ngược lại: chạy bộ dọc bờ từ điểm $A$ một đoạn $x\text{ km}$ với vận tốc $8\text{ km/h}$, rồi chèo thuyền thẳng ra đảo $B$ cách bờ $3\text{ km}$ với vận tốc $4\text{ km/h}$, biết hình chiếu của $B$ trên bờ cách $A$ là $6\text{ km}$)*. Tổng thời gian di chuyển là:

$$T(x) = \dfrac{x}{8} + \dfrac{\sqrt{(6 - x)^2 + 3^2}}{4}.$$

Nếu muốn tổng thời gian đi đúng bằng $1{,}5$ giờ, làm thế nào để biến phương trình $T(x) = 1{,}5$ về dạng $\sqrt{f(x)} = g(x)$ và giải tìm $x$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải phương trình: $\sqrt{x^2 - 3x + 6} = \sqrt{2x + 2}$.

<details>
<summary>Đáp án</summary>

Bình phương hai vế: $x^2 - 3x + 6 = 2x + 2 \iff x^2 - 5x + 4 = 0 \implies x = 1$ hoặc $x = 4$.
Thử lại với $2x + 2 \ge 0$: cả $x = 1$ ($4 \ge 0$) và $x = 4$ ($10 \ge 0$) đều thoả mãn. Vậy $S = \{1; 4\}$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $\sqrt{3x^2 - 4x + 1} = x - 1$.

<details>
<summary>Đáp án</summary>

Điều kiện $x - 1 \ge 0 \iff x \ge 1$.
Bình phương hai vế: $3x^2 - 4x + 1 = x^2 - 2x + 1 \iff 2x^2 - 2x = 0 \iff 2x(x - 1) = 0 \implies x = 0$ (loại vì $< 1$) hoặc $x = 1$ (nhận).
Vậy nghiệm duy nhất $x = 1$.

</details>

**Bài tập 3 (Vận dụng).** Giải phương trình: $\sqrt{x^2 - 4x + 3} = \sqrt{1 - x}$.

<details markdown="1">
<summary>Đáp án</summary>

Bình phương hai vế: $x^2 - 4x + 3 = 1 - x \iff x^2 - 3x + 2 = 0 \implies x = 1$ hoặc $x = 2$.
Thử lại điều kiện $1 - x \ge 0$:
- $x = 1$: $1 - 1 = 0 \ge 0$ (nhận);
- $x = 2$: $1 - 2 = -1 < 0$ (loại!).
Vậy tập nghiệm là $S = \{1\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dạng $\sqrt{f(x)} = \sqrt{g(x)}$: giải $f(x) = g(x)$ rồi thử lại điều kiện $f(x) \ge 0$ (hoặc $g(x) \ge 0$).
- Dạng $\sqrt{f(x)} = g(x)$: giải $f(x) = [g(x)]^2$ rồi **bắt buộc thử lại** vào phương trình ban đầu (hoặc kèm điều kiện $g(x) \ge 0$) để loại nghiệm ngoại lai.
</div>
