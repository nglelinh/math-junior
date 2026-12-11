---
layout: thtt_article
title: "Câu lạc bộ: Cuộc chơi đầu thiên niên kỷ — Kết quả: Sơ hở gì không? — Hướng dẫn đúng hay sai?"
slug: "12-cau-lac-bo"
section: "Câu lạc bộ"
author: "CLB, Kihivi"
issue: 289
month: "07"
year: 2001
magazine_pages: "24"
pages: "24"
lang: vi
permalink: /thtt/289/12-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/photos/header-clb.webp' | relative_url }}" alt="Câu lạc bộ THTT">
</figure>

## Cuộc chơi đầu thiên niên kỷ

Quá nhiều bạn nhận ra chân dung của **GS. TSKH Hà Huy Khoái** (Viện trưởng Viện Toán học Việt Nam). Ưu thế nghiêng hẳn về các bạn sinh viên các trường Đại học ở Huế vì các bạn vừa được giao lưu với giáo sư vào dịp cuối tháng 4. Bạn Nguyễn Văn Hạnh (Bình Sơn, Quảng Ngãi) không những đoán trúng tên, trúng tuổi 55 của giáo sư mà còn đoán đúng cả người chụp ảnh. Ngoài bạn Hạnh, Câu lạc bộ trao thưởng cho 6 bạn đoán đúng $1000‰$ đến từ Quảng Ngãi, Huế và Nam Định. *(CLB)*

---

## Sai lầm ở đâu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Kết quả: Sơ hở gì không?

Có bạn "kết tội" oan cho lời giải: *"Làm gì có $\{x_n\}$ gồm các số vô tỉ mà $\lim_{n\to\infty} x_n = x_0$ hữu tỉ (!)."*

Giả sử $p_i$ là số nguyên dương thứ $i$ không phải là số chính phương thì ta có $\{x_n\}$ với $x_n = \dfrac{1}{\sqrt{p_n}}$ gồm các số vô tỉ $\left(x_1 = \dfrac{1}{\sqrt{2}};\; x_2 = \dfrac{1}{\sqrt{3}};\; x_3 = \dfrac{1}{\sqrt{5}};\; \ldots\right)$ mà $\lim_{n\to\infty} x_n = 0$ hữu tỉ. Một thí dụ khác: $x_n = \sqrt[2n]{2}$ vô tỉ nhưng $\{x_n\} \to 1$.

Vậy "căn bệnh" của lời giải ở đâu? Đó chính là lập luận: **"$f(x_n)$ hữu tỉ, suy ra $\lim_{n\to\infty} f(x_n)$ là số hữu tỉ"!** Thật vậy, nhiều dãy số gồm các số hữu tỉ nhưng giới hạn lại là số vô tỉ, chẳng hạn $\{x_n\}$ với $x_n = \left(1 + \dfrac{1}{n}\right)^n$ hữu tỉ nhưng $\{x_n\} \to e$ là số vô tỉ, hoặc $x_n = \dfrac{1}{n+1} + \dfrac{1}{n+2} + \dots + \dfrac{1}{n+n}$ hữu tỉ nhưng $\{x_n\} \to \ln 2$ vô tỉ.

Lời giải đúng của bài toán này như thế nào? Trong tay KIHIVI đang có 3 lời giải của bài toán này, nhưng xin treo giải thưởng cho bạn nào có lời giải đúng và hay nhất! *(Kihivi)*

### Hướng dẫn đúng hay sai?

Trong cuốn sách *"Hướng dẫn ôn thi tốt nghiệp THCS năm học 2000–2001 – môn Toán"* có hướng dẫn giải bài toán: *"Với giá trị nào của $x$ thì $A = \dfrac{1}{\sqrt{x}(1 - \sqrt{x})}$ đạt giá trị nhỏ nhất"* như sau:

> $A$ nhỏ nhất khi $\sqrt{x}(1 - \sqrt{x})$ đạt giá trị lớn nhất.  
> Đặt $t = \sqrt{x}$ ta có
> $$t(1 - t) = -t^2 + t = -(t^2 - t) = -\left(t^2 - t + \frac{1}{4} - \frac{1}{4}\right) = -\left[\left(t - \frac{1}{2}\right)^2 - \frac{1}{4}\right]$$
> với $t \ge 0$ và $t \ne 1$.
>
> Dễ thấy rằng $-\left[\left(t - \dfrac{1}{2}\right)^2 - \dfrac{1}{4}\right]$ lớn nhất khi $\left(t - \dfrac{1}{2}\right)^2 - \dfrac{1}{4}$ nhỏ nhất, khi đó $t = \dfrac{1}{2}$ hay $\sqrt{x} = \dfrac{1}{2}$. Từ đó tính được $x = \dfrac{1}{4}$; $A = 4$. Vậy giá trị nhỏ nhất của $A$ là $4$.

Theo các bạn, hướng dẫn trên đúng hay sai? Sai ở đâu? Giải đúng phải như thế nào?

Cảm ơn phát hiện của thầy giáo Nguyễn Phước (trường THCS Kim Long, TP. Huế) và bạn Hoàng Tuấn Đức (lớp 9, trường THCS Lê Lợi, Vinh, Nghệ An). *(Kihivi)*
