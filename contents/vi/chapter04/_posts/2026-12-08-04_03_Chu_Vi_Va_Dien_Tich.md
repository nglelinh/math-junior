---
layout: post
title: "Chu vi và diện tích một số hình phẳng"
chapter: '04'
order: 3
lang: vi
categories:
- chapter04
lesson_type: required
excerpt: "Công thức tính chu vi và diện tích hình vuông, hình chữ nhật, hình thang, hình bình hành và hình thoi qua lưới ô vuông."
---

Khi muốn rào lại mảnh vườn hình chữ nhật, ta cần biết **chu vi** để mua lưới thép; còn khi muốn lát gạch kín mặt sân, ta cần biết **diện tích** để tính số viên gạch. Đừng nhầm lẫn hai đại lượng này!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt ý nghĩa của chu vi (độ dài đường bao) và diện tích (phần mặt phẳng bên trong);
- tính chu vi và diện tích hình chữ nhật, hình vuông, hình bình hành, hình thoi, hình thang;
- chia nhỏ một hình phức tạp thành các hình cơ bản để tính diện tích trong thực tế.

</div>

## Công thức chu vi và diện tích

**Chu vi** ($C$) của mọi đa giác là tổng độ dài tất cả các cạnh bao quanh nó. **Diện tích** ($S$) đo số ô vuông đơn vị nằm trọn bên trong hình.

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Bảng công thức diện tích).**

| Hình | Kí hiệu kích thước | Chu vi ($C$) | Diện tích ($S$) |
|---|---|---|---|
| **Hình vuông** | Cạnh $a$ | $4a$ | $a^2$ |
| **Hình chữ nhật** | Dài $a$, rộng $b$ | $2(a + b)$ | $a \cdot b$ |
| **Hình bình hành** | Cạnh $a, b$; đường cao $h$ ứng với $a$ | $2(a + b)$ | $a \cdot h$ |
| **Hình thoi** | Cạnh $a$; hai đường chéo $m, n$ | $4a$ | $\dfrac{1}{2} m \cdot n$ |
| **Hình thang** | Hai đáy $a, b$; chiều cao $h$ | Tổng $4$ cạnh | $\dfrac{(a + b) \cdot h}{2}$ |
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một mảnh vườn hình thang có đáy lớn $18\text{ m}$, đáy nhỏ $12\text{ m}$, chiều cao $8\text{ m}$. Ở giữa vườn có một lối đi hình chữ nhật rộng $1{,}5\text{ m}$, dài $8\text{ m}$. Tính diện tích phần đất trồng cây.

- Diện tích cả mảnh vườn: $S_{\text{vườn}} = \dfrac{(18 + 12) \cdot 8}{2} = 120\text{ m}^2$.
- Diện tích lối đi: $S_{\text{lối}} = 1{,}5 \cdot 8 = 12\text{ m}^2$.
- Diện tích trồng cây: $120 - 12 = 108\text{ m}^2$.
</div>

## Minh hoạ: Đếm ô vuông tính chu vi và diện tích

Hãy chọn các hình khác nhau hoặc tự bật/tắt từng ô vuông trên lưới để thấy hai hình có **cùng diện tích** vẫn có thể có **chu vi khác nhau**:

{% include interactive-frame.html path="interactives/chapter04/area-grid.html" title="Minh hoạ: Đếm ô vuông chu vi và diện tích" description="Bấm lên lưới ô vuông để vẽ hình và theo dõi chu vi cùng diện tích thay đổi." height="420px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính chu vi và diện tích của một hình chữ nhật có chiều dài $12\text{ cm}$ và chiều rộng $5\text{ cm}$.

<details>
<summary>Đáp án</summary>

Chu vi: $C = 2 \cdot (12 + 5) = 34\text{ cm}$.
Diện tích: $S = 12 \cdot 5 = 60\text{ cm}^2$.

</details>

**Bài tập 2 (Thông hiểu).** Một hình thoi có độ dài hai đường chéo là $10\text{ cm}$ và $24\text{ cm}$, cạnh dài $13\text{ cm}$. Tính chu vi và diện tích của hình thoi đó.

<details>
<summary>Đáp án</summary>

Chu vi: $C = 4 \cdot 13 = 52\text{ cm}$.
Diện tích: $S = \dfrac{1}{2} \cdot 10 \cdot 24 = 120\text{ cm}^2$.

</details>

**Bài tập 3 (Vận dụng).** Một căn phòng hình chữ nhật dài $6\text{ m}$, rộng $4\text{ m}$ cần được lát kín bằng các viên gạch hình vuông cạnh $40\text{ cm}$. Hỏi cần ít nhất bao nhiêu viên gạch (giả sử mạch vữa không đáng kể)?

<details>
<summary>Đáp án</summary>

Diện tích căn phòng: $6 \cdot 4 = 24\text{ m}^2 = 240\,000\text{ cm}^2$.
Diện tích một viên gạch: $40 \cdot 40 = 1\,600\text{ cm}^2$.
Số viên gạch cần dùng: $240\,000 : 1\,600 = 150$ viên.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chu vi** đo đường viền ($\text{cm}, \text{m}$); **diện tích** đo bề mặt ($\text{cm}^2, \text{m}^2$).
- Diện tích hình bình hành bằng cạnh nhân chiều cao tương ứng; hình thoi bằng nửa tích hai đường chéo; hình thang bằng nửa tích tổng hai đáy và chiều cao.
- Hình ghép phức tạp có thể chia nhỏ (cộng) hoặc bù khuyết (trừ) từ các hình cơ bản.
</div>
