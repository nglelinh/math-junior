---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Tìm tập hợp điểm» — Bao nhiêu cách chọn?"
slug: "15-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Thanh Cảnh"
issue: 319
month: "01"
year: 2004
magazine_pages: "26–27"
pages: "26–27"
lang: vi
permalink: /thtt/319/15-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp bài: TÌM TẬP HỢP ĐIỂM *(THTT số 315, tháng 9 năm 2003)*

Học sinh đó kêu lên *"Ơ-rê-ka! Tập hợp tâm các đường tròn $C_\alpha$ là đường tròn $(C)$ có PT: $(x + 1)^2 + y^2 = 1$"* là không chính xác. Lí do dẫn đến sai lầm là việc bạn đó đã quên làm bước giới hạn tập hợp điểm, bởi lẽ tham số $\alpha$ bị ràng buộc bởi các điều kiện:
$$(\cos\alpha - 1)^2 + \sin^2\alpha - 3 \ge 0 \quad (\text{ĐK để tồn tại họ đường tròn } C_\alpha)$$
và
$$0 \le \alpha \le \pi \quad (\text{giả thiết bài toán}) \qquad (*)$$

Như vậy đến đây chúng ta có thể khẳng định rằng tập hợp điểm cần tìm chỉ là một phần của đường tròn $(C)$ mà thôi!

**Khắc phục sai lầm:** Có thể giới hạn tập hợp điểm cần tìm như sau:

Từ $(*)$ có
$$\begin{cases} -1 \le \cos\alpha \le -\dfrac{1}{2} \\ 0 \le \alpha \le \pi \end{cases} \iff \frac{2\pi}{3} \le \alpha \le \pi.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/sai-lam-tap-hop-diem.svg' | relative_url }}" alt="Tập hợp tâm I là cung nhỏ AB của đường tròn (C)">
</figure>

Vì $x_I = \cos\alpha - 1$, mà $-1 \le \cos\alpha \le -\dfrac{1}{2}$ nên $-2 \le x_I \le -\dfrac{3}{2}$ $(1)$.

Mặt khác: $y_I = \sin\alpha$, $\alpha \in \left[\dfrac{2\pi}{3}, \pi\right]$, suy ra $0 \le y_I \le \dfrac{\sqrt{3}}{2}$ $(2)$.

Từ $(1), (2)$ suy ra tập hợp các điểm $I$ là cung nhỏ $\overparen{AB}$ của đường tròn $(C)$, trong đó $A(-2, 0)$, $B\left(-\dfrac{3}{2}, \dfrac{\sqrt{3}}{2}\right)$. Phần đảo được tiến hành một cách khá đơn giản.

*Các bạn có lời bình hay hơn cả đến từ Hà Nội, Thanh Hóa, Nghệ An, Quảng Ngãi.*  
*Ngọc Hiển*

### Đề kì này: BAO NHIÊU CÁCH CHỌN?

Trong đề thi tuyển sinh vào các trường Đại học và Cao đẳng thường có bài toán liên quan đến việc tính tổ hợp chập $k$ của $n$ phần tử. Chẳng hạn: *"Từ một nhóm học sinh gồm $7$ nam và $6$ nữ, thầy giáo cần chọn ra $5$ học sinh tham dự mít tinh tại trường với yêu cầu có cả nam và nữ. Hỏi có bao nhiêu cách chọn?"*.

Có thí sinh đã giải như sau: Có $7$ cách chọn $1$ học sinh nam và $6$ cách chọn $1$ học sinh nữ nên có $42$ cách chọn một cặp nam, nữ. Ta chọn thêm $3$ học sinh bất kì trong $11$ em còn lại. Như thế ta cũng có nhóm học sinh thỏa mãn yêu cầu của bài ra. Vậy có tất cả $42\cdot C_{11}^3 = 42 \cdot 165 = 6930$ (cách chọn).

Cách chọn trên có hợp lí không? Theo bạn có bao nhiêu cách chọn?  
*Nguyễn Thanh Cảnh (GV Toán, CĐSP Hưng Yên)*
