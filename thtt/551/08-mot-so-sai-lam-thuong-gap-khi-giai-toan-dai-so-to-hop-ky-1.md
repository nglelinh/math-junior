---
layout: thtt_article
title: "Một số sai lầm thường gặp khi giải toán đại số tổ hợp (Kỳ 1)"
slug: "08-mot-so-sai-lam-thuong-gap-khi-giai-toan-dai-so-to-hop-ky-1"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)"
issue: 551
month: 5
year: 2023
magazine_pages: "33–36"
pages: "33–36"
lang: vi
permalink: /thtt/551/08-mot-so-sai-lam-thuong-gap-khi-giai-toan-dai-so-to-hop-ky-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong Chương trình và Sách giáo khoa toán năm 2006 (Chương trình cũ), nội dung Đại số tổ hợp được dạy ở lớp 11. Trong Chương trình GDPT 2018 (Chương trình mới) nội dung này được chuyển xuống dạy ở lớp 10 (bố trí học ở học kỳ II). Học sinh lớp 11 học theo Chương trình cũ và học sinh lớp 10 học theo Chương trình mới dễ mắc sai lầm khi giải toán Đại số tổ hợp. Bài viết này xin nêu một số sai lầm dễ mắc phải trong quá trình làm bài.

## 1. Sai lầm do không nắm vững khái niệm

**Thí dụ 1.** *Trong một lớp học có $20$ nam và $23$ nữ. Giáo viên chủ nhiệm cần chọn hai học sinh một nam và một nữ đi dự lễ kỉ niệm mừng ngày Quốc khánh. Hỏi giáo viên chủ nhiệm có bao nhiêu cách chọn?*

- **Sai lầm thường gặp.** Áp dụng quy tắc cộng, số cách chọn là $20 + 23 = 43$ cách chọn.
- **Phân tích sai lầm.** Học sinh nhầm lẫn giữa quy tắc cộng và quy tắc nhân. Nếu bài toán chỉ yêu cầu chọn một học sinh thì mới áp dụng quy tắc cộng.
- **Lời giải đúng.** Có $20$ cách chọn nam và $23$ cách chọn nữ. Áp dụng quy tắc nhân có $20 \cdot 23 = 460$ cách chọn.

**Thí dụ 2.** *Lớp 10A có $44$ học sinh. Cần chọn một Ban cán sự gồm $1$ lớp trưởng, $1$ lớp phó và $2$ ủy viên. Có bao nhiêu cách lập ra Ban cán sự lớp?*

- **Sai lầm thường gặp.**
  - *Sai lầm 1.* Chọn $4$ bạn từ $44$ bạn nên số cách là $C_{44}^4$ (không phân biệt chức vụ lớp trưởng, lớp phó).
  - *Sai lầm 2.* Chọn $1$ lớp trưởng, $1$ lớp phó có $A_{44}^2$ cách; chọn $2$ ủy viên trong $42$ học sinh còn lại có $A_{42}^2$ cách (nhầm chỉnh hợp thay vì tổ hợp cho $2$ ủy viên).
  - *Sai lầm 3.* Chọn $1$ lớp trưởng, $1$ lớp phó có $C_{44}^2$ cách; chọn $2$ ủy viên có $C_{42}^2$ cách (nhầm tổ hợp thay vì chỉnh hợp cho lớp trưởng, lớp phó).
- **Lời giải đúng.**
  - *Cách 1.* Chọn $1$ lớp trưởng ($44$ cách), $1$ lớp phó ($43$ cách), $2$ ủy viên ($C_{42}^2$ cách): $44 \cdot 43 \cdot C_{42}^2 = 1629012$ cách.
  - *Cách 2.* Chọn $2$ học sinh làm lớp trưởng và lớp phó ($A_{44}^2$ cách), rồi chọn $2$ ủy viên ($C_{42}^2$ cách): $A_{44}^2 \cdot C_{42}^2 = 1629012$ cách.
  - *Cách 3.* Chọn $4$ học sinh ($C_{44}^4$ cách), rồi chọn $2$ trong $4$ học sinh làm lớp trưởng, lớp phó ($A_4^2 = 12$ cách): $C_{44}^4 \cdot A_4^2 \cdot 1 = 1629012$ cách.

## 2. Sai lầm khi phân chia trường hợp

**Thí dụ 3.** *Từ các chữ số $1, 2, 5, 7, 8$ lập được bao nhiêu số có ba chữ số khác nhau mà số đó nhỏ hơn $278$?*

- **Sai lầm thường gặp.** TH1: $\overline{1ab}$ có $A_4^2 = 12$ số. TH2: $\overline{2ab}$ chọn $a \in \{ 1, 5 \}$ ($2$ cách), $b$ có $3$ cách $\Rightarrow 6$ số. Tổng $18$ số.
- **Phân tích sai lầm.** Trong TH2, $a$ còn có thể bằng $7$ (khi đó $b \in \{ 1, 5 \}$), nên thiếu $2$ số là $271$ và $275$.
- **Lời giải đúng.** TH2 có $2 \cdot 3 + 2 = 8$ số. Vậy có $12 + 8 = 20$ số nhỏ hơn $278$.

**Thí dụ 4.** *Có $15$ học sinh giỏi gồm $6$ học sinh khối 12, $4$ học sinh khối 11 và $5$ học sinh khối 10. Hỏi có bao nhiêu cách chọn ra $6$ học sinh sao cho mỗi khối có ít nhất $1$ học sinh?*

- **Sai lầm thường gặp.** Tính $C_{15}^6 - C_6^6 - C_{10}^6 - C_9^6 - C_{11}^6 = 5005 - 1 - 210 - 84 - 462 = 4248$.
- **Phân tích sai lầm.** Trường hợp $6$ học sinh đều thuộc khối 12 ($C_6^6 = 1$) nằm trong cả $C_{10}^6$ (khối 12 và 11) lẫn $C_{11}^6$ (khối 10 và 12), nên bị trừ tới $3$ lần.
- **Lời giải đúng.** Số cách chọn thỏa mãn là:
$$5005 - 1 - (210 - 1) - 84 - (462 - 1) = 4250 \text{ (cách)}.$$

**Thí dụ 5.** *Trong một hộp có $4$ viên bi đỏ, $5$ bi trắng và $6$ bi vàng. Cần chọn ra $4$ viên từ hộp đó. Hỏi có bao nhiêu cách chọn để trong số $4$ viên đó không có đủ $3$ màu?*

- **Sai lầm thường gặp.**
  - *Sai lầm 1.* Cộng số cách chọn không có trắng ($C_{10}^4 = 210$), không có vàng ($C_9^4 = 126$), không có đỏ ($C_{11}^4 = 330$) ra $666$ cách (đếm lặp $2$ lần các trường hợp $4$ viên cùng một màu).
  - *Sai lầm 2.* Cộng thêm $C_4^4 + C_5^4 + C_6^4 = 21$ vào $666$ thành $687$ cách (lẽ ra phải trừ đi thay vì cộng thêm).
- **Lời giải đúng.**
  - *Cách 1 (trực tiếp).* $4$ bi cùng màu: $C_4^4 + C_5^4 + C_6^4 = 21$; chỉ đỏ và trắng: $C_4^2C_5^2 + C_4^3C_5^1 + C_4^1C_5^3 = 120$; chỉ trắng và vàng: $C_5^2C_6^2 + C_5^3C_6^1 + C_5^1C_6^3 = 310$; chỉ vàng và đỏ: $C_6^2C_4^2 + C_6^3C_4^1 + C_6^1C_4^3 = 194$. Tổng: $21 + 120 + 310 + 194 = 645$ cách.
  - *Cách 2 (gián tiếp).* $C_{15}^4 - (C_4^2C_5^1C_6^1 + C_4^1C_5^2C_6^1 + C_4^1C_5^1C_6^2) = 645$ cách.
  - *Cách 3.* $C_{10}^4 + C_9^4 + C_{11}^4 - (C_4^4 + C_5^4 + C_6^4) = 645$ cách.

*(Kỳ sau đăng tiếp)*
