---
layout: thtt_article
title: "Xác định phương án đun nước tối ưu"
slug: "09-xac-dinh-phuong-an-dun-nuoc-toi-uu"
section: "Toán học và đời sống"
author: "Tạ Văn Tự"
issue: 150
month: "7–8"
year: 1986
magazine_pages: "15–16"
lang: vi
permalink: /thtt/150/09-xac-dinh-phuong-an-dun-nuoc-toi-uu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa chuyên mục Toán học và đời sống">
</figure>

Một gia đình có 3 bếp: bếp thứ nhất đun bằng dầu lửa, bếp thứ hai đun bằng dầu ma dút và bếp thứ ba đun bằng than, cần đun sôi $N$ lít nước. Bài toán đặt ra là xác định phương án đun nước (mỗi bếp đun bao nhiêu lít) sao cho phù hợp với khoảng thời gian cho phép $T$ và lượng nhiên liệu hiện có với chi phí nhỏ nhất.

### Mô hình toán kinh tế

Đặt các tham số và ẩn số:
- $\alpha_1, \alpha_2, \alpha_3$: lượng dầu lửa, dầu ma dút và than cần thiết để đun sôi 1 lít nước (cụ thể $\alpha_1 = 0,11\text{ lít}$, $\alpha_2 = 0,14\text{ lít}$, $\alpha_3 = 0,3\text{ kg}$).
- $\beta_1, \beta_2, \beta_3$: đơn giá 1 lít dầu lửa, 1 lít dầu ma dút và 1 kg than (cụ thể $\beta_1 = 6\text{ đồng}$, $\beta_2 = 4\text{ đồng}$, $\beta_3 = 2\text{ đồng}$).
- $A_1, A_2, A_3$: lượng nhiên liệu tối đa hiện có cho từng bếp ($A_1 = A_2 = 0,3\text{ lít}$, $A_3 = 0,9\text{ kg}$).
- $T$: khoảng thời gian cho phép để đun sôi nước (phút).
- $x_1, x_2, x_3$: lượng nước (lít) đun sôi tương ứng ở bếp 1, bếp 2 và bếp 3.
- $t_1(x_1), t_2(x_2), t_3(x_3)$: thời gian cần thiết để từng bếp đun sôi lượng nước tương ứng.

Ta cần tìm $x_1, x_2, x_3$ đạt giá trị nhỏ nhất của hàm chi phí:
$$F = \alpha_1 \beta_1 x_1 + \alpha_2 \beta_2 x_2 + \alpha_3 \beta_3 x_3 \tag{1}$$
thỏa mãn các ràng buộc:
- Đun sôi đủ lượng nước yêu cầu:
$$x_1 + x_2 + x_3 = N. \tag{2}$$
- Phù hợp với thời gian cho phép:
$$t_1(x_1) \le T, \quad t_2(x_2) \le T, \quad t_3(x_3) \le T. \tag{3}$$
- Không vượt quá lượng nhiên liệu hiện có:
$$\alpha_1 x_1 \le A_1, \quad \alpha_2 x_2 \le A_2, \quad \alpha_3 x_3 \le A_3. \tag{4}$$
- Điều kiện không âm:
$$x_1 \ge 0, \quad x_2 \ge 0, \quad x_3 \ge 0. \tag{5}$$

Qua khảo sát thực tế từng loại bếp, các hàm thời gian được xác định là:
$$t_1(x_1) = 30\tan(0,314 x_1) + 1, \quad t_2(x_2) = 30\tan(0,392 x_2) + 1,5, \quad t_3(x_3) = 60\tan(0,196 x_3) + 12.$$

Rút $x_3 = N - x_1 - x_2$ từ (2) rồi thế vào (1), (3), (4), (5), bài toán quy về tìm cực trị hàm hai biến. Giải bằng phương pháp hình học (như đã giới thiệu ở THTT số 3 năm 1985), ta thu được bảng phương án tối ưu sau:

| $N$ (lít) | Thời gian cho phép $T$ (phút) | $x_1$ | $x_2$ | $x_3$ | Chi phí tối ưu $F_{\min}$ (đồng) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 25 | 0 | 1 | 0 | 0,56 |
| 2 | 30 | 0 | 1,915 | 0,085 | 1,12 |
| 3 | 30 | 0 | 1,915 | 1,085 | 1,72 |
| 4 | 30 | 0 | 1,915 | 2,085 | 2,32 |
| 5 | 30 | 0,865 | 1,915 | 2,22 | 2,98 |

Các phương pháp toán kinh tế trình bày ở trên, kết hợp với máy tính điện tử, có nhiều ứng dụng quan trọng trong nghiên cứu kinh tế và kỹ thuật.
