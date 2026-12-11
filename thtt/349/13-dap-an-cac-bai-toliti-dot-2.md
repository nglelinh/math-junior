---
layout: thtt_article
title: "Đáp án các bài TOLITI đợt 2 (Tháng 4/2006)"
slug: "13-dap-an-cac-bai-toliti-dot-2"
section: "Cuộc thi vui TOLITI 2006"
author: "Vũ Kim – Hoàng Trọng"
issue: 349
month: "07"
year: 2006
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/349/13-dap-an-cac-bai-toliti-dot-2/
---

### Bài TOLITI-4. Nhà toán học xếp thế nào?

Đánh dấu các hình tròn sẫm màu là các nhà toán học, hình tròn trên cùng (số 1) là vị trí nhà toán học đầu tiên. Bằng cách thử và kiểm tra lại ta có kết quả như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/toliti-4.svg' | relative_url }}" alt="Vị trí các nhà toán học trên vòng tròn TOLITI-4">
</figure>

### Bài TOLITI-5. Tận cùng của vũ trụ

**Đáp án:** $89$.

Lũy thừa bậc chẵn của $9$ có dạng $9^{2n} = 81^n$ nên tận cùng là $1$; lũy thừa bậc lẻ của $9$ có dạng $9^{2n+1} = 9^{2n} \cdot 9$ nên tận cùng là $9$. Do đó cả $9^{9^9}$ và $9^{9^{9^9}}$ đều là lũy thừa bậc lẻ nên có chữ số tận cùng là $9$.

Áp dụng khai triển nhị thức Newton với $P = 9^9$ và $Q = 9^{9^9}$:

$$9^{9^9} = (10 - 1)^P = 10^P - C_P^1 10^{P-1} + C_P^2 10^{P-2} - \dots - C_P^{P-2} 10^2 + C_P^{P-1} \cdot 10 - 1,$$

$$9^{9^{9^9}} = (10 - 1)^Q = 10^Q - C_Q^1 10^{Q-1} + C_Q^2 10^{Q-2} - \dots - C_Q^{Q-2} 10^2 + C_Q^{Q-1} \cdot 10 - 1.$$

Suy ra hai chữ số tận cùng của $9^{9^9}$ và $9^{9^{9^9}}$ lần lượt trùng với hai chữ số tận cùng của $P \cdot 10 - 1$ và $Q \cdot 10 - 1$. Vì $P$ và $Q$ đều tận cùng bằng $9$, nên hai chữ số tận cùng của cả hai số đều là $89$.

### Bài TOLITI-6. Chuyển động của quả cầu

Trong cả ba trường hợp, điện trường đều hướng từ trái sang phải, nhưng:
- Điện trường I có cường độ bên phải lớn hơn bên trái (đường sức dày hơn về bên phải);
- Điện trường II có cường độ bên trái lớn hơn bên phải;
- Điện trường III là điện trường đều (cường độ không đổi).

Khi đặt quả cầu kim loại trung hòa điện vào điện trường, do hưởng ứng tĩnh điện, nửa bên trái tích điện âm và nửa bên phải tích điện dương có độ lớn bằng nhau.
- Trong điện trường I: lực tác dụng lên điện tích dương lớn hơn lực tác dụng lên điện tích âm $\Rightarrow$ quả cầu chuyển động về **bên phải**.
- Trong điện trường II: tương tự, quả cầu chuyển động về **bên trái**.
- Trong điện trường III: hợp lực bằng $0$ $\Rightarrow$ quả cầu **đứng yên**.

**Các bạn có lời giải tốt đợt 2 (4/2006):** Nguyễn Anh Minh (Nghệ An), Nguyễn Bình (Thái Bình), Trần Như Ngọc (Đắk Lắk), Nguyễn Thị Hồng Thơm (Nghệ An), Vũ Anh Tuấn (Nam Định), Nguyễn Ngọc Lâm (Hà Nội), Nguyễn Mạnh Khôi (Bắc Ninh), Nguyễn Mạnh Tuấn (Hà Tĩnh), Võ Hà Tĩnh (Nghệ An), Nguyễn Quang Tiến (Quảng Nam).
