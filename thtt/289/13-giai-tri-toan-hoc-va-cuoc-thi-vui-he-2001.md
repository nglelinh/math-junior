---
layout: thtt_article
title: "Giải trí toán học & Cuộc thi Vui hè 2001 — Đề thi vòng thứ hai"
slug: "13-giai-tri-toan-hoc-va-cuoc-thi-vui-he-2001"
section: "Giải trí toán học"
author: "Ngọc Mai & Tòa soạn THTT"
issue: 289
month: "07"
year: 2001
magazine_pages: "Bìa 3 & tr. 21"
pages: "Bìa 3 & tr. 21"
lang: vi
permalink: /thtt/289/13-giai-tri-toan-hoc-va-cuoc-thi-vui-he-2001/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/photos/header-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Màu nào cho hợp

Cứ tưởng các bạn "hoa mắt" bởi 5 màu đan xen nhau thì khó mà nhận ra được lôgic của sự bố trí các màu. Ai ngờ, bạn Nguyễn Đức Thao (7A, THCS Lê Quý Đôn, Bỉm Sơn, Thanh Hóa) đã nêu ra 19 cách lí luận khác nhau để xếp đúng 4 màu vào 4 ô trống như hình bên. Cách đơn giản nhất là các bạn cứ đi lần lượt các ô ở mỗi hàng từ trái sang phải, theo thứ tự từ trên xuống dưới sẽ thấy sự "tuần hoàn" của các màu. Nhiều bạn còn nhận xét được: các ô cùng màu được bố trí thành đường đi của quân mã trên bàn cờ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/mau-nao-cho-hop.svg' | relative_url }}" alt="Bảng màu 5x7 bài Màu nào cho hợp">
  <figcaption>Bảng bố trí 5 màu hoàn chỉnh</figcaption>
</figure>

Sau bạn Nguyễn Đức Thao, các bạn có nhiều cách lí luận hay là Trần Cảnh Tùng (Hưng Yên), Nguyễn Thế Anh (Hà Tây), Thùy Trang (Đà Nẵng), Phan Thành Việt (Phú Yên). *(Ngọc Mai)*

---

## Kết quả: Những con số đẹp

Nhiều bạn tuy không nói ra được lời giải, nhưng cho thêm 3 số đẹp như số 153 là:

$$370 = 3^3 + 7^3 + 0^3, \qquad 371 = 3^3 + 7^3 + 1^3, \qquad 407 = 4^3 + 0^3 + 7^3.$$

Các bạn Trương Phước Giang (Bến Tre), Lê Đăng Tám (Quảng Trị), Nguyễn Quang Tùng (Hà Nội) đã giải quyết khá đơn giản bằng chương trình Pascal:

```pascal
Program Tim_so;
Var a, b, c : integer;
Begin
  For a := 1 to 9 do
    For b := 0 to 9 do
      For c := 0 to 9 do
        If (100*a + 10*b + c = a*a*a + b*b*b + c*c*c) then
          Writeln('a = ', a, ' b = ', b, ' c = ', c);
  Readln;
End.
```

Kết quả chạy chương trình là: $153;\; 370;\; 371;\; 407$.

Bạn Trần Đức Phương (K24E Toán Tin, ĐHSP Hà Nội II) còn giải quyết một loạt bài toán tương tự: *"Tìm số $\overline{x_1 x_2 \ldots x_n}$ thỏa mãn $\overline{x_1 x_2 \ldots x_n} = x_1^n + x_2^n + \dots + x_n^n$ với $n \ge 3;\; n \in \mathbb{N}^*$"* và cho kết quả:

- $n = 4$: $1634;\; 8208;\; 9474$
- $n = 5$: $54748;\; 92727;\; 93084$
- $n = 6$: $548834$
- $n = 7$: $1741725;\; 4210818;\; 9800817;\; 9926315$
- $n = 8$: $24678050;\; 24678051;\; 88593477$
- $n = 9$: $146511208;\; 472335975;\; 534494836;\; 912985153$
- $n = 10$: $4679307774$

Nhiều bạn còn phát hiện thêm tính chất lí thú: nếu lấy một số tự nhiên bất kì và liên tiếp tính tổng các lập phương các chữ số của nó, quá trình sẽ dừng lại ở các con số $1, 153, 370, 371, 407$ hoặc đi vào các chu kì tuần hoàn ("hố đen"):

- $919 \to 1459 \to \dots$; $135 \to 244 \to \dots$;
- $55 \leftrightarrow 250 \leftrightarrow 133 \leftrightarrow 55$;
- $16 \leftrightarrow 127 \leftrightarrow 252 \leftrightarrow 16$. *(Ngọc Mai)*

---

## CUỘC THI VUI HÈ 2001 — ĐỀ THI VÒNG THỨ HAI

**Bài 1. CHUYỂN QUÂN**

Trên một bàn cờ như Hình 1 có 4 quân cờ Đỏ, Vàng, Lam, Tím. Mỗi quân có thể chuyển (một bước) từ ô này sang ô trống khác theo đường chéo của hình chữ nhật $3 \times 4$ ô hoặc $4 \times 3$ ô. Hỏi cần ít nhất là bao nhiêu bước để chuyển 4 quân từ Hình 1 sang Hình 2 và hãy chỉ ra cách chuyển.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/vui-he-bai1.svg' | relative_url }}" alt="Hình 1 và Hình 2 bài Chuyển quân">
  <figcaption>Hình 1 và Hình 2</figcaption>
</figure>

**Bài 2. VƯỜN HOA**

Một khu vườn hình trăng khuyết tạo bởi hai cung của hai đường tròn bằng nhau (xem hình). Một con đường nhỏ đi từ $A$ đến $B$ qua tâm $O$ của hình tròn chia vườn thành hai phần: nửa hình tròn bên phải trồng hoa, phần bên trái trồng rau. Biết tổng độ dài đường dạo quanh vườn và đường $AB$ là $348\text{ m}$. Hỏi diện tích trồng hoa là bao nhiêu mét vuông?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/vui-he-bai2.svg' | relative_url }}" alt="Hình khu vườn hình trăng khuyết bài Vườn hoa">
  <figcaption>Sơ đồ khu vườn</figcaption>
</figure>

**Bài 3. ĐIỀN SỐ**

Hãy điền đủ các số $1, 2, 4, 8, 16, 32, 64, 128, 256$ vào các ô vuông của hình bên sao cho tích các số theo các hàng ngang, hàng dọc và đường chéo đều bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/289/figures/vui-he-bai3.svg' | relative_url }}" alt="Bảng 3x3 bài Điền số">
  <figcaption>Bảng ô vuông $3 \times 3$</figcaption>
</figure>

*Hạn nhận bài là không chậm hơn ngày 31.8.2001 (căn cứ vào dấu bưu điện). Kết quả cuộc thi sẽ công bố trên THTT số 292 ra ngày 15.10.2001. Địa chỉ gửi bài: DỰ THI VUI HÈ — Tạp chí Toán học và Tuổi trẻ, 187 phố Giảng Võ, Hà Nội.*
