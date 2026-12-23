// Kiểm thử hàm tìm kiếm của trang xem: node --test tests/js/*.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { fold, searchUnits } from "../../site/search.js";

const provinces = [
  { code: "99", name: "Thử Nghiệm", full: "Tỉnh Thử Nghiệm", type: "Tỉnh" },
  { code: "98", name: "Đồng Mẫu", full: "Thành phố Đồng Mẫu", type: "Thành phố" },
];
const communes = [
  { code: "99001", name: "Ba Đình", full: "Phường Ba Đình", type: "Phường", p: "99" },
  { code: "99002", name: "Ba Dinh", full: "Xã Ba Dinh", type: "Xã", p: "99" },
  { code: "98001", name: "Đảo Mẫu", full: "Đặc khu Đảo Mẫu", type: "Đặc khu", p: "98" },
];

test("bỏ dấu, đ thành d, chữ thường", () => {
  assert.equal(fold("  Đặc khu  Hoàng Sa "), "dac khu hoang sa");
});

test("tìm không dấu ra cả tên có dấu", () => {
  const codes = searchUnits("dao mau", provinces, communes).map((h) => h.item.code);
  assert.deepEqual(codes, ["98001"]);
});

test("gõ có dấu thì tên đúng dấu đứng trước", () => {
  assert.equal(searchUnits("Ba Đình", provinces, communes)[0].item.code, "99001");
});

test("tìm theo mã", () => {
  const hit = searchUnits("98", provinces, communes)[0];
  assert.equal(hit.kind, "province");
  assert.equal(hit.item.code, "98");
});

test("chuỗi rỗng không trả gì", () => {
  assert.deepEqual(searchUnits("   ", provinces, communes), []);
});
