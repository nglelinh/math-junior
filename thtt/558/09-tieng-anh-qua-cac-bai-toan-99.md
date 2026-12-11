---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 99 & Bài dịch số 97"
slug: "09-tieng-anh-qua-cac-bai-toan-99"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 558
month: 12
year: 2023
magazine_pages: "42–43"
lang: vi
permalink: /thtt/558/09-tieng-anh-qua-cac-bai-toan-99/
---

### Bài số 99

**PROBLEM.** *The below box and whiskers plot shows the information about the shoe sizes of people in a community. Determine the first and the third quartiles and also determine the outliers using $1.5\,\text{IQR}$ criterion.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-09-b99.svg' | relative_url }}" alt="Box and whiskers plot — Shoes sizes (Bài số 99)">
  <figcaption>Shoes sizes — Biểu đồ hộp và ria</figcaption>
</figure>

**Solution:** From the box and whiskers plot we get:
- The first quartile $Q_1 = 4$;
- The third quartile $Q_3 = 10$;
- Then $1.5\,\text{IQR} = 1.5(Q_3 - Q_1) = 9$.

The shoe sizes which are smaller than $Q_1 - 1.5\,\text{IQR}$ or bigger than $Q_3 + 1.5\,\text{IQR}$ are considered the outliers. In this case, the shoe sizes which are bigger than $19$ are the outliers.

#### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| box and whiskers plot | biểu đồ hộp và ria |
| the first quartile | tứ phân vị thứ nhất |
| the third quartile | tứ phân vị thứ ba |
| outlier | phần tử ngoại biên |

*Nguyễn Phú Hoàng Lan (College of Science — Vietnam National University, Hanoi)*

### Bài dịch số 97

**BÀI TOÁN.** *Hai mươi bốn tình nguyện viên được phân bổ cho ba trường học. Cách phân bổ là mỗi trường sẽ nhận ít nhất một tình nguyện viên và tất cả các trường nhận số tình nguyện viên khác nhau. Có bao nhiêu cách khác nhau để phân bổ các tình nguyện viên?*

**Lời giải.** Câu trả lời là **$222$**.

Đầu tiên, tập trung vào điều kiện mỗi trường phải nhận ít nhất một tình nguyện viên. Ta có thể phân bổ một tình nguyện viên vào mỗi trường trước, và sau đó bài toán đã cho được rút gọn thành bài toán: *"Có bao nhiêu cách phân bổ $21$ tình nguyện viên cho ba trường học và một số trường có thể không nhận tình nguyện viên?"*.

Ta có thể đặt $21$ ngôi sao `*` trên một đường thẳng và đặt hai thanh `|` trong hai không gian bất kỳ. Ví dụ, `|****|**...***` có nghĩa là trường đầu tiên không nhận tình nguyện viên, trường thứ hai nhận $4$ tình nguyện viên, và trường cuối cùng nhận $17$ tình nguyện viên. Số cách là:
$$C_{23}^2 = \frac{23 \times 22}{2} = 253 \text{ (cách)}.$$

Thứ hai, ta tập trung vào điều kiện là tất cả các trường nhận được số tình nguyện viên khác nhau.
- Có một trường hợp cả ba trường đều nhận được số tình nguyện viên như nhau đó là $(8, 8, 8)$.
- Và từ $1$ đến $24$ có $10$ số chẵn không bao gồm $16$ và $24$: $2, 4, 6, 8, 10, 12, 14, 18, 20, 22$. Mỗi số trong chúng tương ứng với ba cách phân bổ tình nguyện viên. Ví dụ, số $10$ sẽ cho ba cách $(5, 5, 14), (5, 14, 5), (14, 5, 5)$. Từ đó có $30$ cách để có đúng hai trường nhận được số tình nguyện viên bằng nhau (bạn có thể giải thích tại sao ta loại số $16$ và số $24$ khỏi danh sách trên không?).

Vì vậy có $253 - 1 - 30 = 222$ (cách).

*(Chú ý: Ta xét tất cả các tình nguyện viên đều như nhau và từ đó chúng ta chỉ quan tâm đến số các tình nguyện viên mà mỗi trường sẽ nhận).*

*Lưu ý:* Bài toán này được sưu tầm từ một đề thi Olympic Toán của Trung Quốc.

*Nhận xét.* Kì này bạn Nguyễn Quốc Hoàng Anh (9A, THCS Lý Nhật Quang, Đô Lương, Nghệ An) có bài dịch tốt và gửi bài về Tòa soạn sớm.

*Hồ Hải (Hà Nội)*
