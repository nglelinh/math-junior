---
layout: post
title: "Các số đặc trưng đo xu thế trung tâm của mẫu ghép nhóm"
chapter: '50'
order: 2
lang: vi
categories:
- chapter50
lesson_type: required
excerpt: "Công thức ước lượng số trung bình, trung vị, tứ phân vị và mốt cho bảng tần số ghép nhóm."
---

Khi chỉ có trong tay bảng tần số ghép nhóm (không còn số liệu chi tiết từng người), ta vẫn ước lượng được rất chính xác **số trung bình**, **trung vị**, **tứ phân vị** và **mốt** bằng phương pháp nội suy tuyến tính bên trong nhóm chứa chúng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **số trung bình** $\overline{x} = \dfrac{1}{n}\sum m_i c_i$ của mẫu số liệu ghép nhóm;
- tính **mốt ($M_o$)** của mẫu ghép nhóm;
- xác định nhóm chứa **trung vị ($M_e$)** và **tứ phân vị ($Q_1, Q_3$)** rồi áp dụng công thức nội suy để tính giá trị ước lượng.

</div>

## Công thức số trung bình, trung vị, tứ phân vị và mốt ghép nhóm

Gọi $n = m_1 + m_2 + \ldots + m_k$ là cỡ mẫu, $c_i$ là giá trị đại diện của nhóm $[a_i; a_{i+1})$:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Xu thế trung tâm ghép nhóm).**
1. **Số trung bình:** $\overline{x} = \dfrac{m_1 c_1 + m_2 c_2 + \ldots + m_k c_k}{n}$.
2. **Tứ phân vị $Q_p$ ($p = 1, 2, 3$):** Tìm nhóm $[u_m; u_{m+1})$ đầu tiên có tần số tích luỹ $\ge \dfrac{p \cdot n}{4}$ (với trung vị $M_e = Q_2$, dùng mốc $\dfrac{n}{2}$). Gọi $C$ là tổng tần số các nhóm đứng **trước** nhóm đó và $n_m$ là tần số của chính nhóm đó:
   $$Q_p = u_m + \dfrac{\frac{pn}{4} - C}{n_m} \cdot (u_{m+1} - u_m).$$
3. **Mốt ($M_o$):** Gọi $[u_m; u_{m+1})$ là nhóm có tần số **lớn nhất** ($n_m$):
   $$M_o = u_m + \dfrac{n_m - n_{m-1}}{(n_m - n_{m-1}) + (n_m - n_{m+1})} \cdot (u_{m+1} - u_m).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho bảng thời gian (phút) hoàn thành bài kiểm tra của $40$ học sinh:
$[10; 20)$ ($8$ em); $[20; 30)$ ($18$ em); $[30; 40)$ ($14$ em). Tính $\overline{x}$ và trung vị $M_e$.

- Giá trị đại diện: $15, 25, 35 \implies \overline{x} = \dfrac{8 \cdot 15 + 18 \cdot 25 + 14 \cdot 35}{40} = \dfrac{120 + 450 + 490}{40} = 26{,}5$ phút.
- Tìm $M_e$: vị trí $\dfrac{n}{2} = 20$. Nhóm 1 có $8 < 20$; cộng thêm nhóm 2 là $8 + 18 = 26 \ge 20$, vậy nhóm chứa $M_e$ là $[20; 30)$ với $C = 8, n_m = 18$:
  $$M_e = 20 + \dfrac{20 - 8}{18} \cdot (30 - 20) = 20 + \dfrac{120}{18} \approx 26{,}67\text{ phút}.$$
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter50/grouped-histogram.html" title="Minh hoạ: Biểu đồ tần số ghép nhóm & Số trung bình" description="Điều chỉnh tần số các nhóm để thấy vạch số trung bình x̄ và nhóm mốt thay đổi trực tiếp." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính số trung bình của mẫu ghép nhóm: $[0; 10)$ ($4$), $[10; 20)$ ($6$).

<details>
<summary>Đáp án</summary>

Giá trị đại diện là $5$ và $15$. $\overline{x} = \dfrac{4 \cdot 5 + 6 \cdot 15}{10} = \dfrac{110}{10} = 11$.

</details>

**Bài tập 2 (Thông hiểu).** Với số liệu ở Ví dụ 1 ($[10; 20)$: $8$; $[20; 30)$: $18$; $[30; 40)$: $14$), hãy tính mốt $M_o$.

<details>
<summary>Đáp án</summary>

Nhóm có tần số lớn nhất là $[20; 30)$ ($n_m = 18$, $n_{m-1} = 8$, $n_{m+1} = 14$).
$M_o = 20 + \dfrac{18 - 8}{(18 - 8) + (18 - 14)} \cdot 10 = 20 + \dfrac{10}{14} \cdot 10 \approx 27{,}14$.

</details>

**Bài tập 3 (Vận dụng).** Tiếp tục dùng bảng ở Ví dụ 1 ($n = 40$), tính tứ phân vị thứ nhất $Q_1$.

<details>
<summary>Đáp án</summary>

Vị trí $\dfrac{n}{4} = 10$. Nhóm 1 có $8 < 10$, nên nhóm chứa $Q_1$ là $[20; 30)$ ($C = 8, n_m = 18$).
$Q_1 = 20 + \dfrac{10 - 8}{18} \cdot 10 = 20 + \dfrac{20}{18} \approx 21{,}11$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\overline{x} = \dfrac{\sum m_i c_i}{n}$.
- Để tính $Q_1, M_e, Q_3$, luôn cộng dồn **tần số tích luỹ** để xác định đúng nhóm chứa $\dfrac{n}{4}, \dfrac{n}{2}, \dfrac{3n}{4}$ trước khi thay công thức.
</div>
