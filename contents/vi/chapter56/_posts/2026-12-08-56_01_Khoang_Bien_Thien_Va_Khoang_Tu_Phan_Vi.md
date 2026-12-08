---
layout: post
title: "Khoảng biến thiên và khoảng tứ phân vị của mẫu ghép nhóm"
chapter: '56'
order: 1
lang: vi
categories:
- chapter56
lesson_type: required
excerpt: "Cách tính khoảng biến thiên R và khoảng tứ phân vị Δ_Q của mẫu số liệu ghép nhóm để đo mức độ phân tán và nhận diện giá trị ngoại lệ."
---

Hai lớp học có cùng điểm trung bình là $7{,}5$, nhưng một lớp có điểm trải đều từ $2$ đến $10$, còn lớp kia tập trung chặt từ $6{,}5$ đến $8{,}5$. Để đo độ trải rộng hay mức độ phân tán của dữ liệu đã được gom thành các nhóm $[a_i; a_{i+1})$, ta dùng **khoảng biến thiên** và **khoảng tứ phân vị** của mẫu số liệu ghép nhóm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **khoảng biến thiên** $R$ của mẫu số liệu ghép nhóm;
- xác định các tứ phân vị $Q_1, Q_3$ và tính **khoảng tứ phân vị** $\Delta_Q = Q_3 - Q_1$;
- giải thích ý nghĩa thực tiễn của $R$ và $\Delta_Q$ (đặc biệt là tính bền vững của $\Delta_Q$ trước giá trị bất thường).

</div>

## Khoảng biến thiên

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khoảng biến thiên).** Xét mẫu số liệu ghép nhóm gồm $k$ nhóm liên tiếp có tần số khác $0$: $[a_1; a_2), [a_2; a_3), \dots, [a_k; a_{k+1})$. **Khoảng biến thiên** của mẫu số liệu ghép nhóm đó là:
$$R = a_{k+1} - a_1.$$
</div>

Khoảng biến thiên $R$ rất dễ tính nhưng chỉ phụ thuộc vào đầu mút nhỏ nhất $a_1$ và đầu mút lớn nhất $a_{k+1}$, nên dễ bị ảnh hưởng bởi các nhóm chứa giá trị ngoại lệ.

## Khoảng tứ phân vị

Để loại bỏ ảnh hưởng của $25\%$ số liệu thấp nhất và $25\%$ số liệu cao nhất, ta dùng **khoảng tứ phân vị** $\Delta_Q = Q_3 - Q_1$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tứ phân vị của mẫu ghép nhóm).** Với cỡ mẫu $n = n_1 + n_2 + \dots + n_k$, tứ phân vị thứ $r$ ($r \in \{1, 2, 3\}$) thuộc nhóm $[u_m; u_{m+1})$ đầu tiên có tần số tích luỹ $cf_m \ge \frac{rn}{4}$, và được tính bởi:
$$Q_r = u_m + \frac{\frac{rn}{4} - C}{n_m}\cdot (u_{m+1} - u_m),$$
trong đó $C = cf_{m-1}$ là tần số tích luỹ của nhóm đứng ngay trước nhóm chứa $Q_r$ (quy ước $C = 0$ nếu $m = 1$) và $n_m$ là tần số của nhóm chứa $Q_r$.

**Khoảng tứ phân vị** là:
$$\Delta_Q = Q_3 - Q_1.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thời gian chờ khám bệnh (đơn vị: phút) của $40$ bệnh nhân tại một phòng khám được thống kê như sau:

| Thời gian (phút) | $[0; 5)$ | $[5; 10)$ | $[10; 15)$ | $[15; 20)$ | $[20; 25)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số bệnh nhân ($n_i$) | $4$ | $10$ | $14$ | $8$ | $4$ |

Tính khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$.

**Lời giải.**
- Khoảng biến thiên: $R = 25 - 0 = 25$ (phút).
- Tần số tích luỹ lần lượt là $4, 14, 28, 36, 40$ ($n = 40$).
- Tìm $Q_1$: $\frac{n}{4} = 10$. Nhóm đầu tiên có $cf_m \ge 10$ là $[5; 10)$ với $n_2 = 10, C = 4$:
  $$Q_1 = 5 + \frac{10 - 4}{10}\cdot 5 = 5 + 3 = 8.$$
- Tìm $Q_3$: $\frac{3n}{4} = 30$. Nhóm đầu tiên có $cf_m \ge 30$ là $[15; 20)$ với $n_4 = 8, C = 28$:
  $$Q_3 = 15 + \frac{30 - 28}{8}\cdot 5 = 15 + 1{,}25 = 16{,}25.$$
- Khoảng tứ phân vị: $\Delta_Q = 16{,}25 - 8 = 8{,}25$ (phút).
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**So sánh $R$ và $\Delta_Q$.** $\Delta_Q$ đo độ phân tán của $50\%$ số liệu nằm ở giữa, nên **không bị nhiễu** bởi một vài giá trị quá lớn hoặc quá nhỏ ở hai đầu mút như $R$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Một mẫu số liệu ghép nhóm có nhóm đầu tiên (khác $0$) là $[10; 15)$ và nhóm cuối cùng (khác $0$) là $[40; 45)$. Tính khoảng biến thiên $R$.

<details>
<summary>Đáp án</summary>

$R = 45 - 10 = 35$.

</details>

**Bài tập 2 (Thông hiểu).** Chiều cao (cm) của $32$ cây giống được cho ở bảng:

| Chiều cao (cm) | $[10; 20)$ | $[20; 30)$ | $[30; 40)$ | $[40; 50)$ |
| :--- | :---: | :---: | :---: | :---: |
| Số cây | $6$ | $10$ | $12$ | $4$ |

Tìm khoảng tứ phân vị $\Delta_Q$ (làm tròn đến hàng phần trăm).

<details>
<summary>Đáp án</summary>

Tần số tích luỹ: $6, 16, 28, 32$ ($n = 32$).
- $\frac{n}{4} = 8 \implies Q_1 \in [20; 30)$: $Q_1 = 20 + \frac{8 - 6}{10}\cdot 10 = 22$.
- $\frac{3n}{4} = 24 \implies Q_3 \in [30; 40)$: $Q_3 = 30 + \frac{24 - 16}{12}\cdot 10 = 30 + \frac{20}{3} \approx 36{,}67$.
- $\Delta_Q = Q_3 - Q_1 \approx 36{,}67 - 22 = 14{,}67\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Hai máy đóng gói tự động A và B cho bảng phân bố khối lượng (gam) của $40$ gói trà như sau: máy A có $\Delta_Q = 1{,}4\text{ g}$, máy B có $\Delta_Q = 3{,}2\text{ g}$, cùng có trung vị $50{,}0\text{ g}$. Máy nào hoạt động ổn định hơn? Vì sao?

<details>
<summary>Đáp án</summary>

**Máy A** hoạt động ổn định hơn vì khoảng tứ phân vị $\Delta_Q$ của máy A nhỏ hơn ($1{,}4 < 3{,}2$), chứng tỏ $50\%$ số gói ở giữa tập trung sát quanh mức chuẩn $50\text{ g}$ hơn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khoảng biến thiên: $R = a_{k+1} - a_1$.
- Tứ phân vị: $Q_r = u_m + \frac{\frac{rn}{4} - C}{n_m}(u_{m+1} - u_m)$.
- Khoảng tứ phân vị: $\Delta_Q = Q_3 - Q_1$, bền vững trước các giá trị ngoại lệ.
</div>
