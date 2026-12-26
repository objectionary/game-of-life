// SPDX-FileCopyrightText: Copyright (c) 2022 Anton Shatokhin
// SPDX-License-Identifier: MIT

#include <boost/test/unit_test.hpp>
#include <iostream>
#include <sstream>
#include <string>

#include "../../include/field.h"

namespace {
std::string printed(Field field) {
  std::ostringstream out;
  auto* const prior = std::cout.rdbuf(out.rdbuf());
  field.print();
  std::cout.rdbuf(prior);
  return out.str();
}
}  // namespace

BOOST_AUTO_TEST_CASE(test_field_prints_wide_grid) {
  Field field(Int(2), Int(4));
  const auto populated = field.rec_add(field, {{1, 4}, {2, 3}}, Int(0));
  BOOST_CHECK_EQUAL(
    printed(populated),
    "-------------\n|  . . . o  |\n|  . . o .  |\n-------------\n");
}

BOOST_AUTO_TEST_CASE(test_field_prints_square_grid) {
  Field field(Int(2), Int(2));
  const auto populated = field.rec_add(field, {{1, 2}, {2, 1}}, Int(0));
  BOOST_CHECK_EQUAL(
    printed(populated), "---------\n|  . o  |\n|  o .  |\n---------\n");
}
