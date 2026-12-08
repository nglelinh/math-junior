---
layout: post
title: "Các số đặc trưng đo xu thế trung tâm"
chapter: '41'
order: 2
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Cách tính và ý nghĩa của số trung bình cộng, trung vị (Me), tứ phân vị (Q1, Q2, Q3) và mốt (Mo) của mẫu số liệu."
---

Lương của $4$ nhân viên lần lượt là $8, 9, 10, 11$ triệu, còn giám đốc là $100$ triệu. Nếu tính **số trung bình**, mức lương "trung bình" của nhóm vọt lên $27{,}6$ triệu — con số này không phản ánh đúng thu nhập của đa số nhân viên! Lúc này, **trung vị** ($10$ triệu) và **tứ phân vị** sẽ cho bức tranh trung thực hơn nhiều.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **số trung bình cộng** ($\overline{x}$), **trung vị** ($M_e$), **tứ phân vị** ($Q_1, Q_2, Q_3$) và **mốt** ($M_o$);
- biết khi nào nên dùng **trung vị** thay cho số trung bình (khi mẫu có giá trị bất thường quá lớn hoặc quá nhỏ).

</div>

## Bốn số đặc trưng xu thế trung tâm

Cho mẫu số liệu đã sắp xếp theo thứ tự **không giảm** $x_1 \le x_2 \le \ldots \le x_n$:

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Xu thế trung tâm).**
1. **Số trung bình cộng:** $\overline{x} = \dfrac{x_1 + x_2 + \ldots + x_n}{n}$.
2. **Trung vị ($M_e$):**
   - Nếu $n$ lẻ: $M_e$ là số đứng **chính giữa**.
   - Nếu $n$ chẵn: $M_e$ là **trung bình cộng của hai số đứng giữa**.
3. **Tứ phân vị ($Q_1, Q_2, Q_3$):** Chia mẫu đã sắp xếp thành $4$ phần bằng nhau:
   - $Q_2 = M_e$ (trung vị của cả mẫu).
   - $Q_1$ là trung vị của **nửa số liệu bên trái** $Q_2$ (không tính $Q_2$ nếu $n$ lẻ).
   - $Q_3$ là trung vị của **nửa số liệu bên phải** $Q_2$.
4. **Mốt ($M_o$):** Giá trị có **tần số lớn nhất** trong mẫu (có thể có nhiều mốt).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm $Q_1, Q_2, Q_3$ của mẫu số liệu: `3, 5, 6, 7, 8, 10, 12` ($n = 7$ số đã sắp xếp).

- Số đứng giữa (thứ 4) là $Q_2 = 7$.
- Nửa bên trái gồm `3, 5, 6` $\implies Q_1 = 5$.
- Nửa bên phải gồm `8, 10, 12` $\implies Q_3 = 10$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm mốt và số trung bình của mẫu số liệu: `4, 6, 6, 7, 9, 10`.

<details>
<summary>Đáp án</summary>

Mốt: $M_o = 6$ (xuất hiện $2$ lần, nhiều nhất).
Số trung bình: $\overline{x} = \dfrac{4 + 6 + 6 + 7 + 9 + 10}{6} = \dfrac{42}{6} = 7$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm tứ phân vị $Q_1, Q_2, Q_3$ của mẫu: `12, 5, 8, 15, 7, 10, 20, 6` ($n = 8$).

<details>
<summary>Đáp án</summary>

Sắp xếp tăng dần: `5, 6, 7, 8, 10, 12, 15, 20`.
- $Q_2 = \dfrac{8 + 10}{2} = 9$.
- Nửa trái `5, 6, 7, 8` $\implies Q_1 = \dfrac{6 + 7}{2} = 6{,}5$.
- Nửa phải `10, 12, 15, 20` $\implies Q_3 = \dfrac{12 + 15}{2} = 13{,}5$.

</details>

**Bài tập 3 (Vận dụng).** Một cửa hàng giày bán được $5$ đôi cỡ $38$, $12$ đôi cỡ $39$, $9$ đôi cỡ $40$, $4$ đôi cỡ $41$. Chủ cửa hàng nên nhập cỡ giày nào nhiều nhất dựa trên số đặc trưng nào?

<details>
<summary>Đáp án</summary>

Dựa vào **Mốt ($M_o = 39$)** vì cỡ $39$ có tần số bán cao nhất ($12$ đôi). (Trong trường hợp này, số trung bình có thể ra $39{,}4$ không phải một cỡ giày thực tế!)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phải sắp xếp mẫu tăng dần** trước khi tìm trung vị $M_e$ và tứ phân vị $Q_1, Q_2, Q_3$!
- Mốt dùng cho cả dữ liệu định tính; trung vị ít bị ảnh hưởng bởi giá trị ngoại lai.
</div>
