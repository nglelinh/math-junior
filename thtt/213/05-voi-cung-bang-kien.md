---
layout: thtt_article
title: "Voi cũng bằng kiến?"
slug: "05-voi-cung-bang-kien"
section: "Ống kính cải cách dạy và học toán"
author: "Đào Trường Giang (Vĩnh Phú)"
issue: 213
month: "3"
year: 1995
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/213/05-voi-cung-bang-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/213/photos/ong-kinh-cai-cach.webp' | relative_url }}" alt="Biểu trưng mục Ống kính cải cách dạy và học toán">
</figure>

Trong mục "Định nghĩa và tính chất của nguyên hàm" *(Sách giáo khoa lớp 12 của các tác giả Ngô Thúc Lanh, Vũ Tuấn, Ngô Xuân Sơn)* có giới thiệu các tính chất:

- **2)** Với $a$ là hằng số:
  $$\int a f(x)\,dx = a \int f(x)\,dx.$$
- **3)** Tổng hai nguyên hàm:
  $$\int \big(f_1(x) + f_2(x)\big)\,dx = \int f_1(x)\,dx + \int f_2(x)\,dx.$$

Và phần các phương pháp tính nguyên hàm có nêu định lí: Với các hàm số $f(x)$, $\varphi(t)$ và $\varphi'(t)$ liên tục ta có công thức đổi biến:

$$\int f(x)\,dx = \int f(\varphi(t))\varphi'(t)\,dt. \qquad (*)$$

Việc chứng minh hai tính chất nêu trên cũng như việc chứng minh công thức $(*)$ đều theo một ý tưởng là: đi chứng minh đạo hàm hai vế bằng nhau. Cụ thể, chứng minh tính chất 2):

$$\text{Vì } \left(\int a f(x)\,dx\right)' = a f(x) \quad \text{và} \quad \left(a\int f(x)\,dx\right)' = a \cdot \left(\int f(x)\,dx\right)' = a f(x),$$

từ đó suy ra tính chất 2)! Chứng minh tính chất 3) và $(*)$ cũng tương tự.

Như vậy theo cách chứng minh này *(chỉ vì hai vế có đạo hàm bằng nhau mà kết luận hai vế bằng nhau, bỏ qua hằng số sai khác)* thì: **Voi cũng bằng kiến sao?**

Chúng tôi đề nghị hai phương án sau:

- **Phương án 1:** Không nêu cách chứng minh các tính chất và công thức đó — chỉ thừa nhận, như sách giáo khoa lớp 12 của Phan Đức Chính hoặc sách giáo khoa của Trần Văn Hạo.
- **Phương án 2:** Nếu chứng minh thì nên chứng minh chặt chẽ như sau:
  - Nếu $F(x)$ là một nguyên hàm của $f(x)$ thì $dF(x) = f(x)\,dx \Rightarrow \displaystyle\int dF(x) = \int f(x)\,dx = F(x) + C$.
  - Chú ý hai tính chất của vi phân:
    $$d(kF(x)) = k\,dF(x) \qquad (**)$$
    $$d(F(x) + G(x)) = dF(x) + dG(x).$$
  - Áp dụng vào $(**)$ ta có:
    $$\int k\,dF(x) = \int d(kF(x)) = kF(x) + C = k(F(x) + C') = k\int f(x)\,dx.$$

Các tính chất còn lại được xây dựng tương tự.
