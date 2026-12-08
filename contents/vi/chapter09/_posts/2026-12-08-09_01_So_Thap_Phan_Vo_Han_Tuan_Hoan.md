---
layout: post
title: "Số thập phân vô hạn tuần hoàn"
chapter: '09'
order: 1
lang: vi
categories:
- chapter09
lesson_type: required
excerpt: "Nhận biết phân số nào viết được dưới dạng số thập phân hữu hạn, vô hạn tuần hoàn và cách biểu diễn chu kì."
---

Khi chia $3$ cho $8$, ta dừng lại ở $0{,}375$. Nhưng khi chia $1$ cho $3$, phép chia cứ lặp mãi $0{,}3333\ldots$ không bao giờ hết. Tại sao có phân số dừng được, có phân số lại lặp vô tận theo một **chu kì**?

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt số thập phân **hữu hạn** và số thập phân **vô hạn tuần hoàn**;
- nhận biết nhanh một phân số tối giản viết được thành số thập phân hữu hạn chỉ nhờ phân tích mẫu số;
- viết gọn số thập phân vô hạn tuần hoàn bằng dấu ngoặc ghi chu kì và đổi ngược lại thành phân số.

</div>

## Phân biệt hữu hạn và vô hạn tuần hoàn

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Điều kiện mẫu số).** Cho một **phân số tối giản** với mẫu dương:
- Nếu mẫu **không có ước nguyên tố nào khác $2$ và $5$** thì phân số đó viết được dưới dạng **số thập phân hữu hạn**.
- Nếu mẫu **có ước nguyên tố khác $2$ và $5$** (như $3, 7, 11, \ldots$) thì phân số đó viết được dưới dạng **số thập phân vô hạn tuần hoàn**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Nhớ rút gọn trước!** Phân số $\dfrac{6}{15}$ có mẫu $15 = 3 \cdot 5$ (chứa thừa số $3$), nhưng chưa tối giản! Sau khi rút gọn thành $\dfrac{2}{5}$, mẫu chỉ còn thừa số $5$ nên $\dfrac{6}{15} = 0{,}4$ là số thập phân **hữu hạn**.
</div>

Khi viết số thập phân vô hạn tuần hoàn, ta đặt phần chữ số lặp đi lặp lại trong dấu ngoặc đơn — gọi là **chu kì**:

$$0{,}333\ldots = 0{,}(3), \qquad 0{,}41666\ldots = 0{,}41(6), \qquad 0{,}142857142857\ldots = 0{,}(142857).$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
- $\dfrac{7}{20}$ tối giản, mẫu $20 = 2^2 \cdot 5 \implies$ hữu hạn: $\dfrac{7}{20} = 0{,}35$.
- $\dfrac{5}{12}$ tối giản, mẫu $12 = 2^2 \cdot 3$ (có ước $3$) $\implies$ vô hạn tuần hoàn: $\dfrac{5}{12} = 0{,}41(6)$.
</div>

## Minh hoạ: Chia dài phát hiện chu kì

Hãy thử nhập tử số và mẫu số bất kì để theo dõi từng bước chia dài và thấy ngay thời điểm **số dư bị lặp lại** — đó chính là lúc chu kì bắt đầu:

{% include interactive-frame.html path="interactives/chapter09/decimal-expansion.html" title="Minh hoạ: Chia dài phát hiện chu kì" description="Quan sát quá trình chia dài và số dư lặp lại tạo nên chu kì." height="400px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Trong các phân số sau, phân số nào viết được dưới dạng số thập phân hữu hạn: $\dfrac{3}{8}; \; \dfrac{5}{6}; \; \dfrac{-7}{14}; \; \dfrac{11}{30}$?

<details>
<summary>Đáp án</summary>

- $\dfrac{3}{8}$ ($8 = 2^3$): **hữu hạn** ($0{,}375$).
- $\dfrac{-7}{14} = \dfrac{-1}{2}$ (mẫu $2$): **hữu hạn** ($-0{,}5$).
- $\dfrac{5}{6}$ và $\dfrac{11}{30}$ (mẫu tối giản có ước $3$): vô hạn tuần hoàn.

</details>

**Bài tập 2 (Thông hiểu).** Viết các phân số sau dưới dạng số thập phân vô hạn tuần hoàn (dùng ngoặc chu kì): $\dfrac{4}{9}$ và $\dfrac{5}{11}$.

<details>
<summary>Đáp án</summary>

$\dfrac{4}{9} = 0{,}(4)$; $\quad \dfrac{5}{11} = 0{,}(45)$.

</details>

**Bài tập 3 (Vận dụng).** Tìm chữ số thập phân thứ $100$ sau dấu phẩy của phân số $\dfrac{1}{7} = 0{,}(142857)$.

<details>
<summary>Đáp án</summary>

Chu kì `142857` có độ dài $6$ chữ số.
Chia $100$ cho $6$: $100 = 6 \cdot 16 + 4$ (dư $4$).
Chữ số thứ $100$ trùng với chữ số thứ $4$ trong chu kì `142857`, tức là chữ số **$8$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi số hữu tỉ đều là số thập phân hữu hạn hoặc vô hạn tuần hoàn (và ngược lại).
- Phân số **tối giản** có mẫu chỉ chứa ước nguyên tố $2$ và $5$ $\iff$ số thập phân hữu hạn.
</div>
