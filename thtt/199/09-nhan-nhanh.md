---
layout: thtt_article
title: "Nhân nhanh"
slug: "09-nhan-nhanh"
section: "Truyện Cu Khoai"
author: "Xuân Trung"
issue: 199
month: "1"
year: 1994
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/199/09-nhan-nhanh/
---

Cu Khoai học cộng trừ nhanh lắm. Tôi dạy trong một ngày là nó có thể cộng nhẩm hàng trang số liệu. Hôm nay tôi phải dạy Khoai làm tính nhân. Tôi bảo nó:

– Bây giờ chúng ta học một phép toán lý thú nữa là phép nhân.

– Em biết rồi. Dễ lắm – nó ngắt lời tôi.

– Thử nhân chín với...

– Mười tám. Cu Khoai lại cướp lời.

– Nhưng Khoai phải nhân chín với ba kia mà – Tôi giải thích.

– Nhân chín với mấy mà chả ra mười tám hả cậu.

– Vậy nhân mười tám với...

– Ba mươi sáu... Nhân thì thêm số không bên phải, chia thì bớt chữ số bên phải.

Hóa ra cu Khoai ngay từ khi lọt lòng đã biết nhân đôi và chia đôi. Vì các chữ số mà nó ghi nhận trong đầu mình chỉ là $1$ và $0$ ứng với các trạng thái đóng và ngắt mạch điện. Trong hệ thập phân như chúng tôi đang học ở nhà trường thì nhân với $10$ sẽ thêm số $0$ vào bên phải, còn chia nguyên cho $10$ thì bớt đi chữ số hàng đơn vị. Hệ đếm của cu Khoai là hệ nhị phân do đó nó nhân đôi, chia đôi cực kỳ nhanh. Tôi phải tìm cách giảng giải cho nó biết phép nhân là gì.

– Nhân số $x$ với số $y$ tức là cộng $x$ lần $y$. Thí dụ, nếu em phải nhân $17$ với $15$ thì hãy tưởng tượng là em phải bốc sỏi vào cái hộp này $17$ lần, mỗi lần $15$ viên sỏi.

– Vâng, em bốc $15$ viên vào hộp. Thế là được một lần, còn phải bốc $16$ lần nữa chứ gì?

– Đúng! Khá lắm, em bốc tiếp đi – Tôi động viên.

– Nếu em muốn làm nhanh thì chỉ cần bốc $8$ lần mỗi lần $30$ viên.

– Hay lắm. Tôi đã đoán ra cái vốn nhân đôi và chia đôi của cu Khoai.

– Vậy thì em chưa bốc vội. Hãy thay $8$ lần $30$ viên bằng $4$ lần $60$ viên rồi lại thay bằng $2$ lần $120$ viên hay $1$ lần $240$ viên. Đây cậu ạ! Cu Khoai vừa nói vừa bốc $240$ viên sỏi cho vào hộp.

Tôi nhìn vào hộp và kinh hoàng vì tài nghệ của Cu Khoai. Nó chỉ bốc đúng $2$ lần, lần đầu $15$ viên, lần thứ hai $240$ viên là ra ngay kết quả $17 \times 15 = 15 + 240 = 255$.

| $x$ | $y$ | Hộp | Ghi chú |
|---:|---:|:---:|---|
| $17$ | $15$ | rỗng | |
| $16$ | $15$ | $15$ | Cu Khoai bốc $15$ viên cho vào hộp |
| $8$ | $30$ | | |
| $4$ | $60$ | | |
| $2$ | $120$ | | |
| $1$ | $240$ | $15 + 240$ | Cu Khoai bốc $240$ viên cho vào hộp |

Tôi viết ngay thuật toán do chính cu Khoai nghĩ ra rồi giao cho cu Khoai ghi nhớ để chuẩn bị cho đợt công diễn của các học trò máy vào dịp xuân Giáp Tuất này. Thuật toán đó như sau:

```pascal
Function Nhan(x, y : integer) : integer;
var Hop : integer;
Begin
  Hop := 0; {Lau sach hop}
  While x > 0 do
  Begin
    if odd(x) {x le}
    then Hop := Hop + y; {boc soi}
    x := x shr 1; {xoa chu so hang don vi cua x}
    y := y shl 1; {them 0 cho y}
  End;
  Nhan := Hop;
End;
```
