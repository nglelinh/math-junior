---
layout: thtt_article
title: "Về cách tính tích phân arccos x trên [0, 1]"
slug: "08-ve-cach-tinh-tich-phan-arccosx"
section: "Diễn đàn dạy và học toán"
author: "Trần Lương Công Khanh (Chuyên viên Sở GD&ĐT Bình Thuận)"
issue: 250
month: "04"
year: 1998
magazine_pages: "18"
pages: "18"
lang: vi
permalink: /thtt/250/08-ve-cach-tinh-tich-phan-arccosx/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/photos/dien-dan-day-hoc.webp' | relative_url }}" alt="Diễn đàn dạy và học toán">
</figure>

Sách Giải tích 12 (không chuyên ban) của NXB Giáo dục, phần bài tập cuối chương IV có bài 4.26b: Tính tích phân:
$$I = \int_0^1 \arccos x\,dx.$$

Sách Giải bài tập của NXB Giáo dục hướng dẫn giải bằng phương pháp tích phân từng phần: Đặt $u = \arccos x,\; dv = dx$ và đưa $I$ về dạng:
$$I = \bigl.x\arccos x\bigr|_0^1 + \int_0^1 \frac{x\,dx}{\sqrt{1 - x^2}}.$$

Vì sách giáo khoa chỉ định nghĩa tích phân xác định cho những hàm liên tục trên một đoạn và hàm số $\dfrac{x}{\sqrt{1 - x^2}}$ không liên tục trên $[0, 1]$ nên cách giải trên không phù hợp với lí thuyết đã trình bày (dù hàm số $\dfrac{x}{\sqrt{1 - x^2}}$ khả tích suy rộng trên $[0, 1]$ do chỉ gián đoạn tại một điểm). Chúng tôi đề nghị cách giải khác như sau:

Đặt $x = \cos t,\; t \in \left[0, \dfrac{\pi}{2}\right] \Rightarrow dx = -\sin t\,dt$.

- Nếu $x = 0 \Rightarrow t = \dfrac{\pi}{2}$.
- Nếu $x = 1 \Rightarrow t = 0$.

Suy ra:
$$I = \int_{\pi/2}^0 -t\sin t\,dt = \int_0^{\pi/2} t\sin t\,dt.$$

Đặt $\begin{cases} u = t \\ dv = \sin t\,dt \end{cases} \Rightarrow \begin{cases} du = dt \\ v = -\cos t, \end{cases}$ ta có:
$$I = \bigl.-t\cos t\bigr|_0^{\pi/2} + \int_0^{\pi/2} \cos t\,dt = \bigl.\sin t\bigr|_0^{\pi/2} = 1.$$

Ta cũng có chú ý tương tự đối với bài 4.26d, tính:
$$J = \int_3^5 \sqrt{x^2 - 9}\,dx.$$

Sách Giải tích 12 hướng dẫn dùng tích phân từng phần và được:
$$J = \bigl.x\sqrt{x^2 - 9}\bigr|_3^5 - \int_3^5 \frac{x^2}{\sqrt{x^2 - 9}}\,dx.$$

Tích phân sau cũng không phù hợp với định nghĩa. Với tích phân $J$, có lẽ nên đổi biến số bằng cách đặt $\sqrt{x^2 - 9} = x - t$.

Qua báo Toán học và Tuổi trẻ, chúng tôi cũng mong Phòng Trung học phổ thông của các Sở Giáo dục và Đào tạo chỉ đạo bằng văn bản để ngăn ngừa việc học sinh sử dụng cách giải không phù hợp đối với những bài toán trên đây và tương tự.
