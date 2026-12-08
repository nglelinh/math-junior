---
layout: post
title: "Tập hợp và các phép toán trên tập hợp"
chapter: '34'
order: 2
lang: vi
categories:
- chapter34
lesson_type: required
excerpt: "Tập hợp con, hai tập hợp bằng nhau, các phép giao, hợp, hiệu, phần bù trên biểu đồ Venn và các tập con của R."
---

Mọi đối tượng trong toán học — từ tập nghiệm của một bất phương trình đến tập học sinh giỏi của một lớp — đều được tổ chức thành **tập hợp**. Bốn phép toán giao ($\cap$), hợp ($\cup$), hiệu ($\setminus$) và phần bù giúp ta gộp nhóm, lọc phần chung hoặc loại trừ cực kì gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết tập hợp bằng hai cách (liệt kê và chỉ ra tính chất đặc trưng) và hiểu tập con $A \subset B$;
- thực hiện đúng các phép toán **giao ($A \cap B$)**, **hợp ($A \cup B$)**, **hiệu ($A \setminus B$)** và **phần bù ($C_E A$)**;
- biểu diễn và thực hiện phép toán trên các **khoảng, đoạn, nửa khoảng** của tập số thực $\mathbb{R}$.

</div>

## Các phép toán trên tập hợp và tập con của $\mathbb{R}$

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các phép toán tập hợp).**
- **Giao:** $A \cap B = \{x \mid x \in A \text{ và } x \in B\}$.
- **Hợp:** $A \cup B = \{x \mid x \in A \text{ hoặc } x \in B\}$.
- **Hiệu:** $A \setminus B = \{x \mid x \in A \text{ và } x \notin B\}$.
- Nếu $A \subset E$ thì $E \setminus A$ gọi là **phần bù** của $A$ trong $E$, kí hiệu $C_E A$.
</div>

Các tập con thường gặp của $\mathbb{R}$: khoảng $(a; b)$, đoạn $[a; b]$, nửa khoảng $[a; b)$ và $(a; b]$, cùng các khoảng vô cực $(-\infty; a), [a; +\infty)$. Khi tìm giao hoặc hợp của hai khoảng/đoạn, cách chắc chắn nhất là **vẽ lên trục số**!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $A = [-2; 5)$ và $B = (1; 7]$. Tìm $A \cap B$, $A \cup B$ và $A \setminus B$.

- $A \cap B = (1; 5)$ (phần chung nằm giữa $1$ và $5$, không lấy hai đầu mút $1$ và $5$).
- $A \cup B = [-2; 7]$.
- $A \setminus B = [-2; 1]$ (lấy những số thuộc $A$ nhưng bỏ đi phần $(1; 7]$, nên đầu mút $1$ vẫn giữ lại!).
</div>

## Minh hoạ: Phép toán tập hợp trên biểu đồ Venn

Hãy bấm từng phép toán để quan sát vùng phần tử tương ứng sáng lên mượt mà trên biểu đồ Venn:

{% include interactive-frame.html path="interactives/chapter34/venn-sets.html" title="Minh hoạ: Biểu đồ Venn các phép toán tập hợp" description="Xem trực quan vùng giao, hợp và hiệu của hai tập hợp A và B." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $A = \{1; 2; 3; 5\}$ và $B = \{2; 3; 4; 6\}$. Tìm $A \cap B$ và $A \cup B$.

<details>
<summary>Đáp án</summary>

$A \cap B = \{2; 3\}$; $\;A \cup B = \{1; 2; 3; 4; 5; 6\}$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm $C_{\mathbb{R}} A$ biết $A = (-\infty; 3]$.

<details>
<summary>Đáp án</summary>

Phần bù của $(-\infty; 3]$ trong $\mathbb{R}$ là $\mathbb{R} \setminus (-\infty; 3] = (3; +\infty)$.

</details>

**Bài tập 3 (Vận dụng).** Lớp 10A có $45$ học sinh, trong đó có $25$ bạn thích Toán, $20$ bạn thích Vật lí và $10$ bạn thích cả hai môn. Hỏi có bao nhiêu bạn không thích môn nào trong hai môn này?

<details>
<summary>Đáp án</summary>

Số bạn thích ít nhất một trong hai môn Toán hoặc Vật lí:
$n(T \cup L) = n(T) + n(L) - n(T \cap L) = 25 + 20 - 10 = 35$ bạn.
Số bạn không thích môn nào: $45 - 35 = 10$ bạn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giao ($\cap$)** lấy phần chung ("và"); **Hợp ($\cup$)** lấy gộp ("hoặc"); **Hiệu ($A \setminus B$)** lấy trong $A$ bỏ $B$.
- Công thức đếm phần tử: $n(A \cup B) = n(A) + n(B) - n(A \cap B)$.
</div>
