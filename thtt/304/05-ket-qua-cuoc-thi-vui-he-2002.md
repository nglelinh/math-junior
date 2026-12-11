---
layout: thtt_article
title: "Kết quả Cuộc thi Vui hè 2002"
slug: "05-ket-qua-cuoc-thi-vui-he-2002"
section: "Cuộc thi Vui hè 2002"
author: "Ban biên tập THTT"
issue: 304
month: "10"
year: 2002
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/304/05-ket-qua-cuoc-thi-vui-he-2002/
---

Cuộc thi đã được các bạn hưởng ứng sôi nổi và gửi bài về từ rất sớm. Số đông các bạn tham gia là học sinh Trung học cơ sở. Nhiều bài đúng và trình bày công phu. Có những bạn năm ngoái được giải năm nay lại được giải. Tuy nhiên còn nhiều bạn chỉ ghi kết quả không có lập luận và một số thì lại viết quá dài. Chỉ có bạn *Trần Mạnh Cường* được điểm tối đa và bạn Cường cũng là người được giải Nhất trong cuộc thi năm ngoái. Thế là chúng ta đã có một cuộc thi bổ ích cho một kì hè lí thú. Hẹn gặp lại trong mùa hè sau.

Sau đây là đáp án của cuộc thi.

## Đợt I

### Bài 1. Biến 300 thành 3 hình vuông

Các cách cắt ghép hình dưới đây là cách phân chia thành ít mảnh nhất, ngoài ra còn các cách khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/vui-he-bai1.webp' | relative_url }}" alt="Đáp án Bài 1 Vui hè 2002 — Biến 300 thành 3 hình vuông">
</figure>

### Bài 2. Bao nhiêu cách

Dễ thấy không thể chọn các số sản phẩm từ $5$ trở xuống.

Số lớn nhất là $9$ sản phẩm và dòng cuối ứng với các cột có số $9$ ở dòng trên lại không có số $8, 9$ nên chúng ta chỉ có thể chọn các khả năng có tổng $40$ là $9 + 9 + 8 + 7 + 7$, $9 + 9 + 8 + 8 + 6$, $9 + 8 + 8 + 8 + 7$. Để có hai trường hợp đầu thì chọn $C_\alpha$ và $G_\gamma$ (không thể chọn $G_\varepsilon$ vì nếu thế sẽ mất khả năng của $9$ sản phẩm thứ hai). Cũng vì không thể chọn $G_\varepsilon$ nên không xảy ra trường hợp $9 + 9 + 8 + 7 + 7$. Ứng với tổng $9 + 9 + 8 + 8 + 6$ ta có $1$ cách chọn là $C_\alpha B_\beta G_\gamma D_\lambda H_\varepsilon$.

Trường hợp chỉ có một người cho $9$ sản phẩm (ứng với tổng $9 + 8 + 8 + 8 + 7$) thì phải chọn $C_\alpha$ vì số $7$ ở dòng cuối ứng với $G$ (là người cũng có khả năng cho $9$ sản phẩm nếu đứng máy $\alpha$) mà $7$ lại lớn nhất dòng cuối nên để $G$ đứng máy $\varepsilon$. Các cách tiếp theo là $C_\alpha H_\beta B_\gamma D_\lambda G_\varepsilon$, $C_\alpha B_\beta E_\gamma D_\lambda G_\varepsilon$, $C_\alpha H_\beta E_\gamma D_\lambda G_\varepsilon$. Vậy có **$4$ cách chọn** tất cả.

### Bài 3. Đi tìm tin World Cup

Xét các đường đi từ phòng $A$ đến phòng $B$ qua tất cả các phòng không đóng cửa. Nhận xét: để có đường đi qua một phòng nào đó cần có đường vào và đường ra, nghĩa là số cửa phòng đó phải chẵn ($2$ cửa hoặc $4$ cửa), còn nếu phòng có $3$ cửa thì sau một lần đi qua chỉ còn $1$ cửa, đó là đường cụt cần phải tránh. Ta tìm đường đi theo các bước sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/vui-he-bai3.webp' | relative_url }}" alt="Đáp án Bài 3 Vui hè 2002 — Đi tìm tin World Cup">
</figure>

- **Bước 1.** Vẽ các đường đi qua phòng chỉ có $2$ cửa (đường đậm trên hình), sau đó xuất hiện tiếp các đường đi bắt buộc (đường đôi trên hình) vì nếu đi cách khác sẽ xuất hiện đường cụt.
- **Bước 2.** Xét các đường đi nối các điểm đầu mút các đường đã vẽ ở bước 1:
  - Trong hình chữ nhật $M$ (hàng 8, 9; cột C, D, E, F) có $4$ cách đi là $M_1, M_2, M_3$ (nối 8C–9C, nối 8F–9F) và $M_4$ (nối 8C–8F, nối 9C–9F).
  - Trong hình chữ nhật $N$ (hàng 8, 9, 10; cột G, H, K) có $3$ cách đi là $N_1, N_2$ (nối 9G–10G, nối 8H–8K) và $N_3$ (nối 9G–8H, nối 10G–8K).
  - Trong hình chữ nhật $P$ (hàng 3, 4, 5, 6; cột C, D, E) có $7$ cách đi là $P_1, P_2, P_3$ (nối 3C–6C, nối 3E–4E) và $P_4, P_5, P_6, P_7$ (nối 3C–3E, nối 6C–4E).
  - Trong hình chữ nhật $Q$ (hàng 1, 2; cột E, F, G) có $3$ cách đi là $Q_1, Q_2$ (nối 1E–2E, nối 1G–2G) và $Q_3$ (nối 1E–1G, nối 2E–2G).
- **Bước 3.** Nối các đầu đường đi trong các hình chữ nhật $M - P - Q - N$ theo thứ tự sao cho không có đường gấp khúc khép kín, không có đường đi từ cửa $A$ đến cửa $B$ mà bỏ qua các đường đi ở $P, Q$. Có tất cả **$70$ đường đi** theo sơ đồ sau:
  - $4$ đường: $M_4 - (P_4, P_5, P_6, P_7) - Q_3 - N_3$;
  - $6$ đường: $M_4 - (P_1, P_2, P_3) - (Q_1, Q_2) - N_3$;
  - $24$ đường: $(M_1, M_2, M_3) - (P_4, P_5, P_6, P_7) - Q_3 - (N_1, N_2)$;
  - $36$ đường: $(M_1, M_2, M_3) - (P_1, P_2, P_3) - (Q_1, Q_2) - (N_1, N_2)$.

*(Các bạn đã tìm được đủ 70 đường đi: Lưu Thị Thu Trang, Bùi Mạnh Hoàng, Trần Mạnh Cường, Nguyễn Lâm Hưng, Đào Tuấn Anh).*

## Đợt II

### Bài 4. Tờ báo thứ mấy?

Nhận xét rằng nếu có $1, 3, 9 = 3^2, 27 = 3^3, 81 = 3^4, 243 = 3^5$ tờ báo xếp theo vòng tròn thì sau khi đếm và loại bỏ, tờ số $1$ luôn còn lại cuối cùng. Nếu có $301$ tờ báo thì cần loại bỏ $301 - 243 = 58$ tờ ra khỏi vòng tròn, nghĩa là cần $29$ lần đếm theo nhóm $3$ tờ để loại bỏ $2$ tờ, hay là trước tờ số $1$ trong $243$ tờ còn lại ta cần xếp $29 \times 3 = 87$ tờ. Vậy chọn tờ báo thứ $N = 301 - 87 = 214$ để bắt đầu đếm từ số $1$ thì tờ báo còn lại cuối cùng là tờ báo số $301$.

### Bài 5. Bao nhiêu cách

Trong mỗi ô ta ghi số các đường đi từ ô đó đến ô $B$. Dễ thấy cột bên phải và dòng dưới cùng toàn số $1$. Ô góc trên bên trái cạnh $B$ sẽ là $3$. Trong hình vuông bên trái ta thấy số đường đi từ ô có số $x$ đến ô $B$ theo quy tắc bằng $\alpha + \beta + \gamma$. Từ đó ta lập được đầy đủ bảng số mà mỗi ô ghi số đường đi từ nó về ô $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/figures/fig-vui-he-bai5.svg' | relative_url }}" alt="Bảng đếm đường đi Bài 5 Vui hè 2002">
</figure>

Vậy từ $A$ đến $B$ có tất cả **$63$ cách đi** thỏa mãn yêu cầu đầu bài.

### Bài 6. Hai con vật nào?

Hình hai con vật đẹp nhất của bài này là **con rùa và con thỏ**! Câu chuyện chạy thi của hai con vật này là một bài học hữu ích khi chúng ta thực hiện một công việc nào đó trong cuộc sống. Chúc các bạn sẽ nhanh như chú thỏ, chăm chỉ, kiên trì như chú rùa trong khi làm toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/304/photos/vui-he-bai6.webp' | relative_url }}" alt="Đáp án Bài 6 Vui hè 2002 — Con thỏ và con rùa">
</figure>

---

## Danh sách các bạn đoạt giải Cuộc thi Vui hè 2002

- **Giải Nhất (2 giải):** 1) Trần Mạnh Cường (9B, THCS Lê Hồng Phong, Tp. Yên Bái, *Yên Bái*); 2) Phan Thị Kim Hoa (11A1, THPT chuyên Nguyễn Tất Thành, *Yên Bái*).
- **Giải Nhì (6 giải):** 1) Phan Đức Thiện (12T, THPT NK Hà Tĩnh, *Hà Tĩnh*); 2) Nguyễn Công Anh (8C, THCS Hàn Thuyên, Lương Tài, *Bắc Ninh*); 3) Nguyễn Lâm Hưng (11T, THPT NK, ĐHQG *Tp. Hồ Chí Minh*); 4) Nguyễn Quang Đạt (lớp A2, THPT chuyên Nguyễn Tất Thành, *Yên Bái*); 5) Nguyễn Minh Hoàng (9A, THCS Đoan Hùng, *Phú Thọ*); 6) Quách Thái Sơn (11A12, THPT Việt Đức, *Hà Nội*).
- **Giải Ba (14 giải):** Hàn Ngọc Đức (*Hưng Yên*), Võ Thái Thông (*Khánh Hòa*), Võ Viết Hàn (*Đà Nẵng*), Hoàng Kiên Trung (*Thanh Hóa*), Bùi Mai Thanh Loan (*Vĩnh Long*), Lưu Thị Thu Trang (*Bắc Ninh*), Nguyễn Nam Thanh (*Thanh Hóa*), Nguyễn Duy Liên Phương (*Bình Thuận*), Hoàng An Giang (*Hòa Bình*), Đào Tuấn Anh (*Bắc Giang*), Nguyễn Chí Hiệp (*Hà Nội*), Nguyễn Hữu Hoán (*Vĩnh Phúc*), Trần Xuân Dũng (*Hải Phòng*), Lê Khánh Toàn (*Hà Tĩnh*).
