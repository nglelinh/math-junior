---
layout: thtt_article
title: "Nghịch lí chia giải thưởng cho hai đấu thủ"
slug: "07-nghich-li-chia-giai-thuong-cho-hai-dau-thu"
section: "Toán học và đời sống"
author: "Nguyễn Duy Tiến (ĐHKHTN – ĐHQG Hà Nội)"
issue: 298
month: "04"
year: 2002
magazine_pages: "10, tiếp tr. 11"
pages: "10–11"
lang: vi
permalink: /thtt/298/07-nghich-li-chia-giai-thuong-cho-hai-dau-thu/
---

Hai đấu thủ ngang sức chơi một trò chơi (chỉ có thắng hoặc thua) nghĩa là khả năng chiến thắng của họ là như nhau. Họ thỏa thuận với nhau rằng ai là người đầu tiên thắng $6$ ván thì nhận toàn bộ giải thưởng. Giả sử rằng vì lí do nào đó trò chơi phải dừng lại ở tình huống người thứ nhất thắng $5$ ván, còn người thứ hai thắng $3$ ván. Cần phải phân chia giải như thế nào là hợp lí?

Có nhiều ý kiến trái ngược nhau. Đại đa số cho rằng cần chia theo tỉ lệ $5 : 3$, cũng có ý kiến cho rằng cần chia theo tỉ lệ $2 : 1$ (với lập luận là người thứ nhất thắng nhiều hơn $2$ ván, $2$ là một phần ba của $6$, nên người thứ nhất phải nhận được $1/3$ giải do $2$ lần thắng cuộc, phần còn lại của giải chia đôi, mỗi người một nửa). Nhưng thực ra chia theo tỉ lệ $7 : 1$ là hợp lí hơn cả (lạ quá nhỉ!).

**Giải thích:** Pa-xcan (Pascal) và Phec-ma (Fermat), độc lập với nhau giải thích về tỉ lệ trên theo quan điểm xác suất. Lập luận của Fermat như sau: Nếu tiếp tục chơi thêm $3$ ván "giả tạo" nữa thì đối thủ thứ hai muốn lấy được tất cả giải anh ta phải chiến thắng cả $3$ ván này. Vì vậy xác suất thắng cuộc của anh ta là: $\dfrac{1}{2} \cdot \dfrac{1}{2} \cdot \dfrac{1}{2} = \dfrac{1}{8}$ và do đó xác suất thắng cuộc của đấu thủ thứ nhất là $\dfrac{7}{8}$. Điều này chứng tỏ tỉ lệ $7 : 1$ là hợp lí nhất.

Cách giải thích trên do Pascal và Fermat tìm ra vào năm 1654. Phát kiến này quan trọng tới mức nhiều người cho rằng 1654 là năm sinh của xác suất!

## Chú thích

- Tac-ta-glia (Tartaglia) là người đề nghị chia theo tỉ lệ $2 : 1$, mặc dù ông là người khá tài giỏi (sau một đêm đã tìm ra công thức nghiệm của phương trình bậc ba).
- Trong trường hợp tổng quát khi đấu thủ thứ nhất cần phải thắng thêm $n$ ván nữa mới nhận được giải, còn đấu thủ thứ hai phải thắng thêm $m$ ván nữa mới nhận được giải thì xác suất thắng cuộc của đấu thủ thứ nhất là:
$$2^{-n-m+1} \sum_{j=n}^{n+m-1} C_{n+m-1}^j$$
(Số ván chơi bằng $n + m - 1$ và tất cả các biến cố đồng khả năng là $2^{n+m-1}$).
- Năm 1977 An-đec-sơn (Anderson) đã sử dụng ý tưởng (tiếp tục chơi thêm các ván giả tạo) của Fermat để cho một chứng minh đơn giản của định lí tuyệt diệu sau:

*Giả sử hai đấu thủ chơi trò chơi với quy ước là ai thắng trước $N$ ván sẽ nhận giải. Khi đó đấu thủ khai cuộc sẽ có các xác suất chiến thắng như nhau trong $2$ luật chơi sau đây:*
- *Hoặc chơi lần lượt (người khai cuộc chơi ván đầu, rồi đến đấu thủ của anh ta, và cứ tiếp tục chơi tuần tự như thế),*
- *Hoặc chơi theo cách: ai thắng ván này sẽ được tiếp tục chơi ván sau.*

Trước đó, năm 1976, Kinh-xtơn (Kingston) đã chứng minh định lí này bằng phương pháp tổ hợp.
