---
layout: post
title: "Bội và ước của một số nguyên"
chapter: '02'
order: 4
lang: vi
categories:
- chapter02
lesson_type: required
excerpt: "Mở rộng khái niệm chia hết, bội và ước sang tập hợp số nguyên Z."
---

Ở chương trước, tập các ước của $6$ trong $\mathbb{N}$ là $\{1; 2; 3; 6\}$. Nhưng khi sang tập số nguyên $\mathbb{Z}$, vì $6 = (-2) \cdot (-3)$ nên $-1, -2, -3, -6$ cũng là ước của $6$. Điều này giúp ta giải được các bài toán tìm $x \in \mathbb{Z}$ có nhiều nghiệm đẹp hơn.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết quan hệ chia hết trong tập hợp số nguyên $\mathbb{Z}$;
- liệt kê đầy đủ các ước nguyên (cả âm và dương) và các bội của một số nguyên;
- giải bài toán tìm số nguyên $x$ dựa vào tính chất chia hết.

</div>

## Bội và ước trong $\mathbb{Z}$

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chia hết trong $\mathbb{Z}$).** Cho $a, b \in \mathbb{Z}$ ($b \ne 0$). Ta nói $a$ *chia hết* cho $b$ (kí hiệu $a \;\vdots\; b$) nếu tồn tại số nguyên $q$ sao cho $a = b \cdot q$. Khi đó $a$ là *bội* của $b$ và $b$ là *ước* của $a$.
</div>

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Nếu $d$ là một ước nguyên dương của $a$ thì $-d$ cũng là một ước của $a$. Do đó tập các ước trong $\mathbb{Z}$ luôn có cả phần dương và phần âm đối xứng nhau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- Tập các ước của $6$ trong $\mathbb{Z}$ là $\operatorname{Ư}(6) = \{-6; -3; -2; -1; 1; 2; 3; 6\}$.
- Một số bội của $-4$ là $0; 4; -4; 8; -8; 12; -12; \ldots$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Tìm số nguyên $x$ biết $(x + 1)$ là ước của $5$.

Các ước nguyên của $5$ là $\{-5; -1; 1; 5\}$. Ta lập bảng:

- $x + 1 = -5 \implies x = -6$
- $x + 1 = -1 \implies x = -2$
- $x + 1 = 1 \implies x = 0$
- $x + 1 = 5 \implies x = 4$

Vậy $x \in \{-6; -2; 0; 4\}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Liệt kê tất cả các ước nguyên của $-8$.

<details>
<summary>Đáp án</summary>

$\operatorname{Ư}(-8) = \{-8; -4; -2; -1; 1; 2; 4; 8\}$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm các số nguyên $x$ thoả mãn $6 \;\vdots\; (x - 2)$.

<details>
<summary>Đáp án</summary>

$x - 2 \in \{-6; -3; -2; -1; 1; 2; 3; 6\} \implies x \in \{-4; -1; 0; 1; 3; 4; 5; 8\}$.

</details>

**Bài tập 3 (Vận dụng).** Tìm các số nguyên $n$ sao cho $n + 5$ chia hết cho $n + 1$.

<details>
<summary>Đáp án</summary>

Ta viết $n + 5 = (n + 1) + 4$. Vì $(n + 1) \;\vdots\; (n + 1)$, để $(n + 5) \;\vdots\; (n + 1)$ thì $4 \;\vdots\; (n + 1)$.
Suy ra $n + 1 \in \{-4; -2; -1; 1; 2; 4\} \implies n \in \{-5; -3; -2; 0; 1; 3\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trong $\mathbb{Z}$, mỗi ước dương $d$ luôn đi kèm ước đối $-d$.
- Để tìm $n$ sao cho biểu thức chứa $n$ chia hết cho $n + k$, ta tách phần chia hết cho $n + k$ để đưa về dạng hằng số chia hết cho $n + k$.
</div>
