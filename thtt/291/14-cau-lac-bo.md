---
layout: thtt_article
title: "Câu lạc bộ: Kết quả Cuộc chơi đầu thiên niên kỷ — Sai lầm ở đâu? — Đính chính"
slug: "14-cau-lac-bo"
section: "Câu lạc bộ"
author: "CLB, Kihivi, Hồ Công Dũng, THTT"
issue: 291
month: "09"
year: 2001
magazine_pages: "24, 8"
pages: "24, 8"
lang: vi
permalink: /thtt/291/14-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Kết quả: Cuộc chơi đầu thiên niên kỷ

Chỉ có $9$ bạn nhận ra GS. Vũ Thanh Khiết, người "gác sân Vật Lý" của tạp chí Toán học và Tuổi trẻ. Nhưng đến phần tuổi của GS thì số bạn đoán sai là $100\%$. Chân dung GS được chụp tại Cuộc gặp gỡ thân mật của Tòa soạn TH&TT nhân ngày Báo chí Cách mạng Việt Nam ($21\text{–}6\text{–}2001$). Khi ấy GS đã $66$ tuổi.

Xin trao tặng phẩm cho bạn **Đào Thành Trung**, lớp 10A1, THPT Yên Dũng I, Yên Dũng, Bắc Giang là người đoán chỉ sai (ít hơn) có $9$ tuổi!

Nào các bạn hãy tiếp tục cuộc chơi tháng này (Đoán tuổi và biết ai qua ảnh):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/photos/cuoc-choi-doan-tuoi-291.webp' | relative_url }}" alt="Ảnh nhân vật Cuộc chơi đầu thiên niên kỉ mới số 291">
  <figcaption>Cuộc chơi đầu thiên niên kỉ mới (tr. 8): Người trong ảnh là ai? Ảnh chụp khi bao nhiêu tuổi?</figcaption>
</figure>

*— CLB*

## Sai lầm ở đâu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/291/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Tiểu mục Sai lầm ở đâu?">
</figure>

### Kết quả: Hướng dẫn đúng hay sai?

Rất nhiều "bác sĩ" THCS tham gia hội chẩn và kết luận đúng: đây là sai lầm hay "mắc" khi tìm GTLN, GTNN của một phân thức mà tử thức và mẫu thức chưa phải là luôn dương. Một số bạn lại đưa ra tiếp những lời giải sai khác để bảo vệ đáp số $A$ nhỏ nhất bằng $4$.

Kết luận đúng của bài toán này là: **$A$ không có giá trị nhỏ nhất.**

*Thật vậy:* Vì $A < 0 \iff x > 1$ nên giả sử $A$ có giá trị nhỏ nhất khi $x = x_0$ thì $x_0 > 1$. Khi đó xét $x_0 > x_1 > 1$ thì $\sqrt{x_0} + \sqrt{x_1} > 1 \implies \sqrt{x_0}^2 - \sqrt{x_1}^2 > \sqrt{x_0} - \sqrt{x_1} \implies \sqrt{x_0}(1 - \sqrt{x_0}) < \sqrt{x_1}(1 - \sqrt{x_1}) < 0 \implies \dfrac{1}{\sqrt{x_0}(1 - \sqrt{x_0})} > \dfrac{1}{\sqrt{x_1}(1 - \sqrt{x_1})} \implies A(x_0) > A(x_1)$.

Điều này mâu thuẫn với giả thiết $A(x_0)$ là giá trị nhỏ nhất của $A$. Chứng tỏ $A$ không có GTNN.

Xin trao tặng phẩm cho các bạn: Trần Tiến Hoàng (Quảng Trị), Phan Thành Việt (Phú Yên), Bùi Ngọc Sáng (Hưng Yên), Nguyễn Văn Đức (Thanh Hóa), Nguyễn Duy Khánh (Lào Cai), Huỳnh Thanh Quang (Khánh Hòa) và bạn Q.G.T (Hải Dương). — *KIHIVI*

### Phải chăng kết quả đúng rồi?

Trong một số sách tham khảo hình học 12, ta thường gặp bài toán với lời giải như sau:

**Đề toán.** Trong mặt phẳng tọa độ $Oxy$ cho $A(4; 5)$, $B(-2; -7)$ và đường thẳng $(d): 3x - y - 4 = 0$. Tìm điểm $M$ trên $(d)$ sao cho tam giác $MAB$ cân.

**Lời giải.** Gọi $M(x; y)$ là điểm cần tìm.
$M \in (d) \iff 3x - y - 4 = 0 \iff y = 3x - 4 \iff M(x; 3x - 4)$.
$\triangle MAB$ cân tại $M$ khi:
$$MA = MB \iff MA^2 = MB^2 \iff (4 - x)^2 + (9 - 3x)^2 = (-2 - x)^2 + (-3 - 3x)^2 \iff 84x = 84 \iff x = 1 \iff M(1; -1).$$

Bạn thấy lời giải trên có sơ hở gì không? Nếu sơ hở thì bạn có thể giải quyết bài toán trên như thế nào?

*— Hồ Công Dũng (GV THPT Trần Hưng Đạo, Bình Thuận)*

> **Đính chính:** Trong Đề ra kì này THTT số 290 (8/2001) ở đề bài T9/290 in là *tam giác $ABC$*, xin sửa lại là *tam giác nhọn $ABC$*. Thành thật xin lỗi tác giả và bạn đọc. — *THTT*
