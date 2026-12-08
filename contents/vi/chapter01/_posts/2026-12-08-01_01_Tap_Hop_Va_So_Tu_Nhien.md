---
layout: post
title: "Tập hợp và số tự nhiên"
chapter: '01'
order: 1
lang: vi
categories:
- chapter01
lesson_type: required
excerpt: "Cách mô tả tập hợp, tập hợp số tự nhiên, hệ thập phân và số La Mã."
---

Trên bàn học của bạn có chiếc bút mực, quyển vở, thước kẻ và compa. Nếu gom cả bốn món đồ đó lại thành một nhóm gọi là $A$, ta nói $A$ là một **tập hợp**, còn từng món đồ là một **phần tử** của $A$. Toán học dùng đúng ý tưởng "gom nhóm" đơn giản này làm nền tảng cho mọi con số và hình vẽ.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết tập hợp, phần tử thuộc ($\in$) hay không thuộc ($\notin$) tập hợp;
- viết một tập hợp bằng cách liệt kê phần tử hoặc chỉ ra tính chất đặc trưng;
- đọc, viết số tự nhiên trong hệ thập phân và số La Mã đến $30$.

</div>

## Tập hợp và cách viết tập hợp

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tập hợp và kí hiệu).** Một *tập hợp* (gọi tắt là *tập*) bao gồm những đối tượng nhất định; mỗi đối tượng đó là một *phần tử*.

- $x \in A$: phần tử $x$ *thuộc* tập hợp $A$.
- $y \notin A$: phần tử $y$ *không thuộc* tập hợp $A$.

Có hai cách thường dùng để mô tả một tập hợp:

1. **Liệt kê các phần tử** bên trong cặp dấu ngoặc nhọn $\{ \dots \}$, mỗi phần tử viết một lần, thứ tự tuỳ ý.
2. **Chỉ ra tính chất đặc trưng** cho các phần tử của tập hợp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Gọi $M$ là tập hợp các số tự nhiên nhỏ hơn $5$.

- Cách 1 (liệt kê): $M = \{0; 1; 2; 3; 4\}$.
- Cách 2 (tính chất đặc trưng): $M = \{x \in \mathbb{N} \mid x < 5\}$.

Ta có $3 \in M$, còn $7 \notin M$.
</div>

## Tập hợp số tự nhiên và hệ thập phân

Các số $0, 1, 2, 3, \ldots$ lập thành tập hợp các **số tự nhiên**, kí hiệu là $\mathbb{N} = \{0; 1; 2; 3; \ldots\}$. Nếu bỏ số $0$, ta có tập hợp các số tự nhiên khác $0$, kí hiệu là $\mathbb{N}^* = \{1; 2; 3; \ldots\}$.

Trong **hệ thập phân**, cứ $10$ đơn vị ở một hàng lại làm thành $1$ đơn vị ở hàng liền trước. Ví dụ, số $\overline{abc}$ biểu diễn:

$$\overline{abc} = a \cdot 100 + b \cdot 10 + c \qquad (a \ne 0).$$

<div class="textbook-statement" markdown="1">
**Ghi nhớ (Số La Mã).** Bảy chữ số La Mã cơ bản thường gặp ở mặt đồng hồ hoặc mục lục sách: $\mathrm{I} = 1$, $\mathrm{V} = 5$, $\mathrm{X} = 10$. Viết bên phải là cộng thêm ($\mathrm{VI} = 6$, $\mathrm{XII} = 12$); viết $\mathrm{I}$ bên trái $\mathrm{V}$ hoặc $\mathrm{X}$ là bớt đi $1$ ($\mathrm{IV} = 4$, $\mathrm{IX} = 9$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Đọc và viết số:

- $2\,045 = 2 \cdot 1000 + 0 \cdot 100 + 4 \cdot 10 + 5$ (hai nghìn không trăm bốn mươi lăm).
- Số La Mã $\mathrm{XIV} = 10 + (5 - 1) = 14$; số $29$ viết là $\mathrm{XXIX}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Viết tập hợp $A$ các chữ cái xuất hiện trong từ `"TOAN HOC"`.

<details>
<summary>Đáp án</summary>

Mỗi phần tử chỉ liệt kê một lần: $A = \{\mathrm{T}; \mathrm{O}; \mathrm{A}; \mathrm{N}; \mathrm{H}; \mathrm{C}\}$.

</details>

**Bài tập 2 (Thông hiểu).** Viết tập hợp $B = \{x \in \mathbb{N}^* \mid x \le 6\}$ bằng cách liệt kê phần tử.

<details>
<summary>Đáp án</summary>

Vì $x \in \mathbb{N}^*$ nên $x \ge 1$. Do đó $B = \{1; 2; 3; 4; 5; 6\}$.

</details>

**Bài tập 3 (Vận dụng).** Tìm một số tự nhiên có hai chữ số, biết rằng nếu viết thêm chữ số $0$ vào giữa hai chữ số của nó thì được số mới gấp $9$ lần số ban đầu.

<details>
<summary>Đáp án</summary>

Gọi số cần tìm là $\overline{ab}$ ($1 \le a \le 9$, $0 \le b \le 9$). Theo đề bài:

$$\overline{a0b} = 9 \cdot \overline{ab} \iff 100a + b = 9(10a + b) = 90a + 9b \iff 10a = 8b \iff 5a = 4b.$$

Vì $a, b$ là chữ số và $a \ne 0$, suy ra $a = 4$, $b = 5$. Số cần tìm là $45$ (kiểm tra: $405 = 9 \cdot 45$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Có hai cách viết tập hợp: liệt kê phần tử hoặc nêu tính chất đặc trưng.
- $\mathbb{N} = \{0; 1; 2; \ldots\}$ và $\mathbb{N}^* = \{1; 2; 3; \ldots\}$.
- Hiểu giá trị theo hàng trong hệ thập phân giúp giải nhanh các bài toán cấu tạo số.
</div>
