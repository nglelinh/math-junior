---
layout: post
title: "Phương trình và hệ hai phương trình bậc nhất hai ẩn"
chapter: '25'
order: 2
lang: vi
categories:
- chapter25
lesson_type: required
excerpt: "Khái niệm phương trình bậc nhất hai ẩn ax + by = c, tập nghiệm là đường thẳng và ý nghĩa hình học của hệ hai phương trình."
---

Một vé người lớn giá $50\,000$ đồng, vé trẻ em giá $30\,000$ đồng. Tổng tiền bán vé một buổi tối thu được $4\,500\,000$ đồng: $50x + 30y = 4\,500$. Một phương trình có tới hai ẩn số $x, y$ thì có vô số cặp nghiệm nằm trên một **đường thẳng**; muốn tìm ra một cặp $(x; y)$ duy nhất, ta cần ghép thêm một phương trình nữa để tạo thành **hệ phương trình**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **phương trình bậc nhất hai ẩn** $ax + by = c$ ($a \neq 0$ hoặc $b \neq 0$);
- kiểm tra một cặp số $(x_0; y_0)$ có phải là nghiệm của phương trình hoặc của **hệ hai phương trình** không;
- hiểu ý nghĩa hình học: nghiệm của hệ chính là **giao điểm** của hai đường thẳng.

</div>

## Phương trình bậc nhất hai ẩn

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình bậc nhất hai ẩn).** Là phương trình có dạng:

$$ax + by = c,$$

trong đó $a, b, c$ là các số đã biết và **$a \neq 0$ hoặc $b \neq 0$**.
Mỗi cặp số $(x_0; y_0)$ thoả mãn $ax_0 + by_0 = c$ là một **nghiệm**. Tập hợp các điểm biểu diễn tất cả nghiệm của phương trình này trên mặt phẳng $Oxy$ là một **đường thẳng**.
</div>

## Hệ hai phương trình bậc nhất hai ẩn

Cho hệ gồm hai phương trình bậc nhất hai ẩn:

$$\begin{cases} ax + by = c \\ a'x + b'y = c'. \end{cases}$$

Cặp $(x_0; y_0)$ là **nghiệm của hệ** khi nó đồng thời là nghiệm của **cả hai phương trình** — tức là điểm $M(x_0; y_0)$ là **giao điểm** của hai đường thẳng!

## Minh hoạ: Giao điểm của hai đường thẳng

Hãy chuyển qua lại giữa $3$ trường hợp (cắt nhau, song song, trùng nhau) và kéo thanh trượt để quan sát nghiệm của hệ trên đồ thị:

{% include interactive-frame.html path="interactives/chapter25/linear-system-graph.html" title="Minh hoạ: Hệ hai phương trình bậc nhất hai ẩn" description="Quan sát giao điểm của hai đường thẳng ứng với nghiệm duy nhất, vô nghiệm và vô số nghiệm." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Trong các cặp số $(2; 1)$ và $(1; 3)$, cặp nào là nghiệm của hệ $\begin{cases} 2x + y = 5 \\ x - y = 1 \end{cases}$?

<details>
<summary>Đáp án</summary>

Thay $(2; 1)$: $2(2) + 1 = 5$ (đúng) và $2 - 1 = 1$ (đúng) $\implies$ **$(2; 1)$ là nghiệm của hệ**.
Thay $(1; 3)$: $2(1) + 3 = 5$, nhưng $1 - 3 = -2 \neq 1$ $\implies$ không phải nghiệm.

</details>

**Bài tập 2 (Thông hiểu).** Viết công thức nghiệm tổng quát của phương trình $2x - y = 4$ và cho $2$ nghiệm cụ thể.

<details>
<summary>Đáp án</summary>

Từ $2x - y = 4 \implies y = 2x - 4$. Công thức nghiệm tổng quát: $(x; 2x - 4)$ với $x \in \mathbb{R}$.
Hai nghiệm cụ thể: $(0; -4)$ và $(2; 0)$.

</details>

**Bài tập 3 (Vận dụng).** Dựa vào vị trí tương đối của hai đường thẳng, dự đoán số nghiệm của hệ $\begin{cases} x + y = 3 \\ 2x + 2y = 5 \end{cases}$.

<details>
<summary>Đáp án</summary>

Hai đường thẳng lần lượt là $y = -x + 3$ và $y = -x + 2{,}5$. Chúng có cùng hệ số góc $a = -1$ nhưng khác tung độ gốc ($3 \neq 2{,}5$), nên **song song**. Vậy hệ **vô nghiệm**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hai đường thẳng **cắt nhau** $\iff$ hệ có **nghiệm duy nhất**.
- **Song song** $\iff$ hệ **vô nghiệm**; **trùng nhau** $\iff$ hệ có **vô số nghiệm**.
</div>
