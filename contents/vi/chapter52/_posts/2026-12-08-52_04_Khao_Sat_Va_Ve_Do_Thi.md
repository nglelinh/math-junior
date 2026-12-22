---
layout: post
title: "Khảo sát sự biến thiên và vẽ đồ thị hàm số"
chapter: '52'
order: 4
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Sơ đồ khảo sát và vẽ đồ thị ba họ hàm số trọng tâm: hàm bậc ba, hàm phân thức bậc nhất trên bậc nhất và bậc hai trên bậc nhất."
---

Ghép bốn mảnh ghép lại — tập xác định, đạo hàm xét chiều biến thiên/cực trị, giới hạn tìm tiệm cận, và bảng biến thiên — ta có quy trình **khảo sát sự biến thiên và vẽ đồ thị** chuẩn xác cho ba họ hàm số xuất hiện dày đặc nhất trong chương trình Lớp 12 và đề thi tốt nghiệp THPT.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện đầy đủ sơ đồ $3$ bước khảo sát sự biến thiên và vẽ đồ thị hàm số;
- nhận diện nhanh hình dáng, tâm đối xứng và dấu của các hệ số từ đồ thị của **hàm bậc ba**, **hàm phân thức $\dfrac{ax + b}{cx + d}$** và **hàm $\dfrac{ax^2 + bx + c}{mx + n}$**;
- vận dụng đồ thị để giải quyết bài toán **tương giao** (biện luận số nghiệm phương trình theo tham số $m$).

</div>

## Bài toán mở đầu

Giả sử bạn cần phác thảo nhanh hình dáng đường cong chi phí trung bình $\overline{C}(x) = \dfrac{x^2 + 2x + 4}{x}$ ($x > 0$) hoặc dự đoán số nghiệm của phương trình $x^3 - 3x^2 + 2 = m$ khi tham số $m$ thay đổi. Nếu chỉ chấm vài điểm rời rạc $(x; y)$, ta rất dễ bỏ sót điểm cực trị hoặc vẽ sai hướng uốn ở vô cực. Nhưng chỉ cần một quy trình khảo sát có hệ thống, toàn bộ "khung xương" của đồ thị sẽ hiện ra rõ nét chỉ trong vài dòng!

**Câu hỏi:** Quy trình khảo sát chuẩn gồm những bước nào, và làm sao nhìn vào đồ thị của ba họ hàm số trọng tâm để đọc ngay dấu các hệ số cũng như tâm đối xứng của chúng?

## Trực giác và Khám phá

Mỗi họ hàm số đều có một "dấu vân tay" hình học riêng giúp ta nhận diện và kiểm tra chéo kết quả tính toán:
- **Hàm bậc ba ($y = ax^3 + bx^2 + cx + d$):** Đồ thị có dạng chữ **N** (hoặc **N ngược**), luôn nhận **điểm uốn** ($y'' = 0$) làm **tâm đối xứng**. Mẹo cực nhanh: nhìn **nhánh ngoài cùng bên phải** ($x \to +\infty$) — nhánh này đi **lên** thì $a > 0$, đi **xuống** thì $a < 0$.
- **Hàm phân thức $\dfrac{ax + b}{cx + d}$ ($ad - bc \neq 0$):** Đạo hàm luôn mang một dấu cố định (không bao giờ có cực trị!), gồm hai nhánh đối xứng nhau qua **giao điểm của TCĐ và TCN**.
- **Hàm phân thức $\dfrac{ax^2 + bx + c}{mx + n}$ (không chia hết):** Có một TCĐ và một TCX cắt nhau tại **tâm đối xứng**. Đồ thị hoặc có hai cực trị (một nhánh hướng lên tạo cực tiểu, một nhánh hướng xuống tạo cực đại), hoặc đơn điệu trên từng khoảng khi phương trình $y' = 0$ vô nghiệm.


### Video ngắn: Dấu vân tay hình học và tâm đối xứng của ba họ đồ thị

Nhận diện nhanh dấu hệ số $a$, điểm uốn của hàm bậc ba và giao điểm tiệm cận làm tâm đối xứng của hàm phân thức.

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5204-curve-sketching.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5204-curve-sketching.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Sơ đồ khảo sát sự biến thiên và vẽ đồ thị hàm số.**

1. **Bước 1: Tìm tập xác định** của hàm số.
2. **Bước 2: Sự biến thiên:**
   - Tính đạo hàm $y'$, tìm các điểm tại đó $y' = 0$ hoặc $y'$ không xác định.
   - Tính các giới hạn tại vô cực, giới hạn vô cực và tìm các đường tiệm cận (nếu có).
   - Lập **bảng biến thiên** (ghi rõ dấu $y'$, chiều biến thiên, cực trị và các giới hạn).
   - Kết luận khoảng đồng biến, nghịch biến và cực trị.
3. **Bước 3: Vẽ đồ thị:**
   - Vẽ các đường tiệm cận (nếu có) và xác định **tâm đối xứng** của đồ thị.
   - Tìm giao điểm với trục tung $Oy$ ($x = 0$), trục hoành $Ox$ ($y = 0$, nếu giải được) và lấy thêm vài điểm đối xứng để vẽ trơn tru.
</div>

<div class="textbook-theorem" markdown="1">
**Đặc trưng nhận diện nhanh ba họ hàm số trọng tâm.**

1. **Hàm bậc ba $y = ax^3 + bx^2 + cx + d$ ($a \neq 0$):**
   - Nhánh phải cùng đi lên $\iff a > 0$; đi xuống $\iff a < 0$.
   - Có $2$ cực trị $\iff \Delta'_{y'} = b^2 - 3ac > 0$; luôn đơn điệu trên $\mathbb{R} \iff b^2 - 3ac \le 0$.
   - Tâm đối xứng (điểm uốn): $x_I = -\dfrac{b}{3a}$ (nghiệm của $y'' = 0$).
2. **Hàm phân thức $y = \dfrac{ax + b}{cx + d}$ ($c \neq 0, ad - bc \neq 0$):**
   - $y' = \dfrac{ad - bc}{(cx + d)^2}$ không đổi dấu (không có cực trị).
   - Tâm đối xứng: $I\left(-\dfrac{d}{c}; \dfrac{a}{c}\right)$ (giao của TCĐ và TCN).
3. **Hàm phân thức $y = \dfrac{ax^2 + bx + c}{mx + n}$ ($a \neq 0, m \neq 0$, tử không chia hết cho mẫu):**
   - Có $1$ TCĐ ($x = -\dfrac{n}{m}$) và $1$ TCX ($y = \alpha x + \beta$); tâm đối xứng là giao điểm của TCĐ và TCX.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Vẽ nhánh đồ thị phân thức cắt hoặc vồng ra khỏi tiệm cận:** Đồ thị phải tiến sát dần vào đường tiệm cận khi $x \to \pm\infty$ hoặc $x \to x_0^\pm$, không được vẽ cong ngược ra xa tiệm cận hay chạm vào TCĐ.
- **Tính sai dấu $y'$ của hàm $\dfrac{ax + b}{cx + d}$:** Công thức $y' = \dfrac{ad - bc}{(cx + d)^2}$ chỉ đúng khi viết đúng thứ tự $x$ trước, hằng số sau ở cả tử và mẫu (nếu mẫu là $1 - x$ thì phải viết thành $-x + 1$ trước khi tính $ad - bc$).
- **Nhầm số giao điểm với số nghiệm:** Số nghiệm của phương trình $f(x) = m$ đúng bằng số giao điểm của đồ thị $(C): y = f(x)$ và đường thẳng nằm ngang $y = m$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khảo sát hàm phân thức bậc nhất trên bậc nhất).** Khảo sát sự biến thiên của hàm số $y = \dfrac{2x - 1}{x - 1}$.

- **Tập xác định:** $D = \mathbb{R} \setminus \{1\}$.
- **Đạo hàm:** $y' = \dfrac{2(-1) - (-1)(1)}{(x - 1)^2} = \dfrac{-1}{(x - 1)^2} < 0\;\forall x \neq 1$.
- **Giới hạn và tiệm cận:**
  - $\lim_{x \to 1^-} y = +\infty$, $\lim_{x \to 1^+} y = -\infty \implies$ TCĐ: $x = 1$.
  - $\lim_{x \to \pm\infty} y = 2 \implies$ TCN: $y = 2$.
- **Kết luận:** Hàm số **nghịch biến** trên từng khoảng $(-\infty; 1)$ và $(1; +\infty)$, không có cực trị. Đồ thị nhận $I(1; 2)$ làm tâm đối xứng, cắt trục tung tại $(0; 1)$ và cắt trục hoành tại $\left(\dfrac{1}{2}; 0\right)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khảo sát hàm bậc ba và biện luận tương giao).** Khảo sát hàm số $y = x^3 - 3x^2 + 2$ và tìm $m$ để phương trình $x^3 - 3x^2 + 2 = m$ có $3$ nghiệm phân biệt.

- **Tập xác định:** $D = \mathbb{R}$.
- **Đạo hàm:** $y' = 3x^2 - 6x = 0 \iff x = 0$ hoặc $x = 2$.
  - $\lim_{x \to -\infty} y = -\infty$, $\lim_{x \to +\infty} y = +\infty$.
- **Chiều biến thiên và cực trị:**
  - $y' > 0$ trên $(-\infty; 0)$ và $(2; +\infty)$ (đồng biến); $y' < 0$ trên $(0; 2)$ (nghịch biến).
  - Đạt **cực đại** tại $x = 0$, $y_{\text{CĐ}} = 2$; đạt **cực tiểu** tại $x = 2$, $y_{\text{CT}} = 8 - 12 + 2 = -2$.
  - Điểm uốn (tâm đối xứng): $y'' = 6x - 6 = 0 \iff x = 1 \implies I(1; 0)$.
- **Biện luận tương giao:** Đường thẳng nằm ngang $y = m$ cắt đồ thị $(C)$ tại $3$ điểm phân biệt khi và chỉ khi $m$ nằm giữa giá trị cực tiểu và giá trị cực đại:
  $$y_{\text{CT}} < m < y_{\text{CĐ}} \iff -2 < m < 2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Khảo sát hàm phân thức bậc hai trên bậc nhất).** Khảo sát hàm số $y = \dfrac{x^2 - 2x + 2}{x - 1}$.

- **Tập xác định:** $D = \mathbb{R} \setminus \{1\}$.
- **Chia đa thức:** $y = x - 1 + \dfrac{1}{x - 1}$.
  - TCĐ: $x = 1$; TCX: $y = x - 1$. Tâm đối xứng là giao điểm $I(1; 0)$.
- **Đạo hàm:** $y' = 1 - \dfrac{1}{(x - 1)^2} = \dfrac{(x - 1)^2 - 1}{(x - 1)^2} = \dfrac{x(x - 2)}{(x - 1)^2} = 0 \iff x = 0$ hoặc $x = 2$.
- **Chiều biến thiên và cực trị:**
  - Đồng biến trên $(-\infty; 0)$ và $(2; +\infty)$; nghịch biến trên $(0; 1)$ và $(1; 2)$.
  - Đạt **cực đại** tại $x = 0$ với $y_{\text{CĐ}} = -2$; đạt **cực tiểu** tại $x = 2$ với $y_{\text{CT}} = 2$.
</div>

## Ứng dụng

Kĩ năng đọc và phân tích đồ thị hàm số được dùng trực tiếp trong **kĩ thuật, tài chính và phân tích chính sách**:

- **Đường cong Laffer trong kinh tế học:** Khi chính phủ đặt thuế suất $t$ ($0\% \le t \le 100\%$), tổng thu ngân sách $R(t)$ thường có dạng một đường cong tăng lên tới một cực đại rồi giảm dần về $0$ (vì thuế quá cao khiến hoạt động sản xuất thu hẹp). Dựa vào đồ thị hàm số, các nhà kinh tế xác định được mức thuế suất tối ưu và tránh vùng thuế gây sụt giảm nguồn thu.
- **Đếm nhanh số nghiệm của phương trình phức tạp (phương pháp đồ thị):** Trong kĩ thuật, nhiều phương trình phi tuyến không giải được bằng công thức đại số (như $x^3 - 3x = m$ hay $\dfrac{2x - 1}{x - 1} = kx$). Chỉ cần phác thảo đồ thị vế trái, ta biết ngay phương trình có bao nhiêu nghiệm và nằm trong khoảng nào để chạy thuật toán tìm nghiệm số!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đồ thị hàm nhất biến và tâm đối xứng]({{ site.baseurl }}/public/images/chapter52/ex_52_04_rational_sym.svg)

**Câu 1.** Tìm giao điểm của đồ thị hàm số $y = \dfrac{2x + 4}{x - 1}$ với hai trục tọa độ $Ox$, $Oy$ và xác định tâm đối xứng của đồ thị.

<details markdown="1">
<summary>Đáp án</summary>

- Giao với $Oy$ ($x = 0$): $y = -4 \implies A(0; -4)$.
- Giao với $Ox$ ($y = 0$): $2x + 4 = 0 \implies x = -2 \implies B(-2; 0)$.
- TCĐ: $x = 1$; TCN: $y = 2 \implies$ tâm đối xứng $I(1; 2)$.

</details>

**Câu 2.** Cho hàm số $y = -x^3 + 3x + 1$. Không vẽ hình, hãy tìm khoảng đồng biến, nghịch biến và hai điểm cực trị của đồ thị hàm số.

<details markdown="1">
<summary>Đáp án</summary>

$y' = -3x^2 + 3 = 0 \iff x = -1$ hoặc $x = 1$.
- Nghịch biến trên $(-\infty; -1)$ và $(1; +\infty)$; đồng biến trên $(-1; 1)$.
- Điểm cực tiểu của đồ thị: $(-1; -1)$; điểm cực đại của đồ thị: $(1; 3)$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa đồ thị hàm bậc ba hệ số a âm]({{ site.baseurl }}/public/images/chapter52/ex_52_04_cubic_neg.svg)

**Câu 3.** Đồ thị hàm số $y = \dfrac{ax + b}{cx + d}$ có TCĐ là $x = -2$, TCN là $y = 3$ và đi qua điểm $M(0; 1)$. Biết $c = 1$, hãy tìm $a, b, d$.

<details markdown="1">
<summary>Đáp án</summary>

Với $c = 1$:
- TCĐ $x = -\dfrac{d}{1} = -2 \implies d = 2$.
- TCN $y = \dfrac{a}{1} = 3 \implies a = 3$.
- Đi qua $M(0; 1) \implies \dfrac{b}{d} = 1 \implies b = d = 2$.
Vậy hàm số là $y = \dfrac{3x + 2}{x + 2}$.

</details>

**Câu 4.** Một hàm số bậc ba $y = ax^3 + bx^2 + cx + d$ có đồ thị không có điểm cực trị nào và luôn đi xuống từ trái sang phải. Hệ số $a$ và biệt thức $\Delta' = b^2 - 3ac$ có dấu như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Vì đồ thị luôn đi xuống (nghịch biến trên $\mathbb{R}$), nên $a < 0$ và $y' = 3ax^2 + 2bx + c \le 0\;\forall x \in \mathbb{R}$, suy ra $\Delta' = b^2 - 3ac \le 0$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Chứng minh rằng đồ thị hàm số $y = x^3 - 3x^2 + 4$ nhận điểm uốn $I(1; 2)$ làm tâm đối xứng (tức là với mọi điểm $M(1 + h; y(1 + h))$ trên đồ thị thì điểm đối xứng $M'(1 - h; 4 - y(1 + h))$ cũng nằm trên đồ thị).

<details markdown="1">
<summary>Đáp án</summary>

Ta tính $f(1 + h) + f(1 - h)$ với $f(x) = x^3 - 3x^2 + 4$:
- Viết $f(x) = (x - 1)^3 - 3(x - 1) + 2$.
- Khi đó $f(1 + h) = h^3 - 3h + 2$ và $f(1 - h) = -h^3 + 3h + 2$.
- Suy ra $f(1 + h) + f(1 - h) = 4 = 2 \cdot y_I$, tức $I(1; 2)$ là trung điểm của mọi cặp điểm đối xứng $M, M'$ trên đồ thị!

</details>

**Câu 6.** Cho hàm số $y = \dfrac{x^2 + 2x + 2}{x + 1}$. Tìm tất cả các giá trị của $m$ để đường thẳng $y = m$ cắt đồ thị tại $2$ điểm phân biệt.

<details markdown="1">
<summary>Đáp án</summary>

Viết $y = x + 1 + \dfrac{1}{x + 1}$ ($x \neq -1$). Đạo hàm $y' = 1 - \dfrac{1}{(x + 1)^2} = 0 \iff x = 0$ hoặc $x = -2$.
- Tại $x = -2$: $y_{\text{CĐ}} = -2$.
- Tại $x = 0$: $y_{\text{CT}} = 2$.
Lập bảng biến thiên cho thấy nhánh trái nhận giá trị trong $(-\infty; -2]$, nhánh phải nhận giá trị trong $[2; +\infty)$.
Do đó đường thẳng $y = m$ cắt đồ thị tại $2$ điểm phân biệt khi và chỉ khi **$m < -2$ hoặc $m > 2$**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Lan nhìn vào đồ thị hàm số $y = \dfrac{ax + b}{cx + d}$ thấy: đồ thị đồng biến trên từng khoảng xác định, giao trục tung tại điểm có tung độ âm, TCĐ nằm bên phải trục tung và TCN nằm phía trên trục hoành. Biết $c > 0$, bạn Lan suy ra $d < 0$, $a > 0$, $b < 0$. Lập luận của bạn Lan đúng hết chưa? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Ta kiểm tra từng suy luận với $c > 0$:
- TCĐ $x = -\dfrac{d}{c} > 0$ (bên phải $Oy$) $\implies d < 0$ (**Đúng**).
- TCN $y = \dfrac{a}{c} > 0$ (phía trên $Ox$) $\implies a > 0$ (**Đúng**).
- Giao $Oy$ tại $y(0) = \dfrac{b}{d} < 0$. Vì $d < 0$ nên $\dfrac{b}{d} < 0 \iff \mathbf{b > 0}$!
Bạn Lan kết luận $b < 0$ là **sai** (vì quên chia hai vế bất đẳng thức cho số âm $d < 0$ thì phải đổi chiều!).

</details>

**Câu 8.** So sánh hình dạng đồ thị của hai hàm số $y = x^3 - 3x$ và $y = x^3 + 3x$: tại sao chỉ đổi dấu hệ số $c$ từ $-3$ thành $+3$ lại làm mất hoàn toàn hai cực trị của đồ thị?

<details markdown="1">
<summary>Đáp án</summary>

- Với $y = x^3 - 3x$: $y' = 3x^2 - 3 = 0$ có $2$ nghiệm phân biệt $x = \pm 1$, tạo ra $1$ cực đại và $1$ cực tiểu (hình chữ N uốn lượn).
- Với $y = x^3 + 3x$: $y' = 3x^2 + 3 \ge 3 > 0$ với mọi $x \in \mathbb{R}$, nên hàm luôn đồng biến không có điểm dừng nào (đồ thị đi lên trơn tru).

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Cho đồ thị $(C): y = \dfrac{2x - 1}{x - 1}$. Hãy tìm hai điểm $M$ thuộc $(C)$ có hoành độ và tung độ đều là **số nguyên**, và giải thích vì sao mọi tiếp tuyến của $(C)$ đều cắt hai tiệm cận tạo thành một tam giác có diện tích không đổi!

**Câu 10.** Từ đồ thị $(C): y = f(x)$, làm thế nào để suy ra nhanh đồ thị của hàm số $y = \lvert f(x) \rvert$ và $y = f(\lvert x \rvert)$ bằng các phép đối xứng qua trục $Ox$ và trục $Oy$? Hãy thử áp dụng cho $f(x) = x^3 - 3x$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm toạ độ tâm đối xứng của đồ thị hàm số $y = \dfrac{3x + 2}{x - 2}$.

<details>
<summary>Đáp án</summary>

TCĐ: $x = 2$, TCN: $y = 3$. Tâm đối xứng là giao điểm $I(2; 3)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm toạ độ điểm uốn (tâm đối xứng) của đồ thị hàm bậc ba $y = x^3 - 6x^2 + 9x - 1$.

<details>
<summary>Đáp án</summary>

$y' = 3x^2 - 12x + 9$, $y'' = 6x - 12 = 0 \implies x = 2$.
Tại $x = 2$: $y(2) = 8 - 24 + 18 - 1 = 1$. Tâm đối xứng là $I(2; 1)$.

</details>

**Bài tập 3 (Vận dụng).** Hàm số bậc ba $y = ax^3 + bx^2 + cx + d$ có đồ thị cắt trục tung tại điểm $(0; 2)$, nhánh bên phải đi lên, đạt cực trị tại $x = -1$ và $x = 1$. Xác định dấu của $a, c, d$.

<details>
<summary>Đáp án</summary>

- Nhánh bên phải đi lên $\implies a > 0$.
- Cắt $Oy$ tại $(0; 2) \implies d = 2 > 0$.
- Hai cực trị trái dấu ($-1$ và $1$) nằm ở hai phía trục $Oy$: tích hai nghiệm của $y' = 3ax^2 + 2bx + c = 0$ là $\dfrac{c}{3a} = (-1)(1) = -1 < 0$. Vì $a > 0$ nên $c < 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhìn **nhánh ngoài cùng bên phải** của hàm bậc ba để biết ngay dấu hệ số $a$; điểm uốn ($y'' = 0$) là **tâm đối xứng**.
- Giao điểm hai tiệm cận của hàm phân thức luôn là **tâm đối xứng** của đồ thị.
- Biện luận số nghiệm phương trình $f(x) = m$ quy về đếm số giao điểm giữa đồ thị $y = f(x)$ và đường thẳng nằm ngang $y = m$.
</div>
